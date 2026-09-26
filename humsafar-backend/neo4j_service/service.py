import os
from datetime import datetime, timedelta
from typing import Optional

from dotenv import load_dotenv
from neo4j import GraphDatabase

from schemas.models import (
    DocumentRequirement,
    OfficialSource,
    Procedure,
    ProcedureStatus,
    Step,
    LLMProvider,
    SourceType,
)

load_dotenv()

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USER = os.getenv("NEO4J_USER")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

FRESHNESS_DAYS = int(os.getenv("FRESHNESS_DAYS", "30"))
FRESHNESS_WINDOW = timedelta(days=FRESHNESS_DAYS)

driver = GraphDatabase.driver(
    NEO4J_URI,
    auth=(NEO4J_USER, NEO4J_PASSWORD)
)


def is_connected() -> bool:
    try:
        driver.verify_connectivity()
        return True
    except Exception:
        return False


def get_fresh_procedure(
    service: str,
    jurisdiction: str
) -> Optional[Procedure]:
    with driver.session() as session:
        record = session.execute_read(
            _get_procedure,
            service,
            jurisdiction,
            True
        )

    if not record:
        return None

    return _build_procedure(record)


def get_stale_procedure(
    service: str,
    jurisdiction: str
) -> Optional[Procedure]:
    with driver.session() as session:
        record = session.execute_read(
            _get_procedure,
            service,
            jurisdiction,
            False
        )

    if not record:
        return None

    return _build_procedure(record)


def _get_procedure(
    tx,
    service: str,
    jurisdiction: str,
    fresh_only: bool
):
    procedure_result = tx.run(
        """
        MATCH (p:Procedure {
            service: $service,
            jurisdiction: $jurisdiction
        })
        RETURN p
        """,
        service=service,
        jurisdiction=jurisdiction
    ).single()

    if not procedure_result:
        return None

    p = procedure_result["p"]

    if fresh_only:
        verified_at = p.get("verified_at")

        if not verified_at:
            return None

        verified_at = datetime.fromisoformat(verified_at)

        if datetime.now() - verified_at > FRESHNESS_WINDOW:
            return None

    documents = list(
        tx.run(
            """
            MATCH (p:Procedure)-[:HAS_DOCUMENT]->(d:Document)
            WHERE p.service = $service
              AND p.jurisdiction = $jurisdiction
            RETURN d
            """,
            service=service,
            jurisdiction=jurisdiction
        )
    )

    steps = list(
        tx.run(
            """
            MATCH (p:Procedure)-[:HAS_STEP]->(s:Step)
            WHERE p.service = $service
              AND p.jurisdiction = $jurisdiction

            OPTIONAL MATCH (s)-[:REQUIRES_DOCUMENT]->(d:Document)
            OPTIONAL MATCH (s)-[:DEPENDS_ON]->(dep:Step)

            RETURN s,
                   collect(DISTINCT d) AS documents,
                   collect(DISTINCT dep) AS dependencies
            ORDER BY s.order
            """,
            service=service,
            jurisdiction=jurisdiction
        )
    )

    sources = list(
        tx.run(
            """
            MATCH (p:Procedure)-[:HAS_SOURCE]->(src:Source)
            WHERE p.service = $service
              AND p.jurisdiction = $jurisdiction
            RETURN src
            """,
            service=service,
            jurisdiction=jurisdiction
        )
    )

    return {
        "procedure": p,
        "documents": documents,
        "steps": steps,
        "sources": sources
    }


def _build_procedure(record) -> Procedure:
    p = record["procedure"]

    documents = []

    for item in record["documents"]:
        d = item["d"]

        documents.append(
            DocumentRequirement(
                id=d["id"],
                name=d.get("name", ""),
                description=d.get("description")
            )
        )

    steps = []

    for item in record["steps"]:
        s = item["s"]

        required_documents = [
            d["id"]
            for d in item["documents"]
            if d
        ]

        dependencies = [
            dep["id"]
            for dep in item["dependencies"]
            if dep
        ]

        steps.append(
            Step(
                id=s["id"],
                order=s.get("order", 0),
                title=s.get("title", ""),
                description=s.get("description", ""),
                department=s.get("department"),
                office=s.get("office"),
                documents=required_documents,
                depends_on=dependencies,
                fee=s.get("fee"),
                application_url=s.get("application_url"),
                source_ids=[]
            )
        )

    sources = []

    for item in record["sources"]:
        src = item["src"]

        sources.append(
            OfficialSource(
                id=src["id"],
                title=src.get("title", ""),
                url=src["url"],
                domain=src.get("domain", ""),
                source_type=src.get(
                    "source_type",
                    SourceType.OTHER
                ),
                verified_at=(
                    datetime.fromisoformat(src["verified_at"])
                    if src.get("verified_at")
                    else None
                )
            )
        )

    return Procedure(
        service=p["service"],
        jurisdiction=p["jurisdiction"],
        eligibility=p.get("eligibility"),
        prerequisites=[],
        documents=documents,
        steps=sorted(steps, key=lambda x: x.order),
        sources=sources,
        verified_at=(
            datetime.fromisoformat(p["verified_at"])
            if p.get("verified_at")
            else None
        ),
        status=p.get(
            "status",
            ProcedureStatus.PARTIAL
        ),
        llm_provider_used=p.get(
            "llm_provider_used",
            LLMProvider.NONE
        )
    )


def save_procedure(procedure: Procedure) -> None:
    with driver.session() as session:
        session.execute_write(
            _save_procedure,
            procedure
        )


def _save_procedure(tx, procedure: Procedure) -> None:
    tx.run(
        """
        MERGE (p:Procedure {
            service: $service,
            jurisdiction: $jurisdiction
        })
        SET p.eligibility = $eligibility,
            p.verified_at = $verified_at,
            p.status = $status,
            p.llm_provider_used = $llm_provider_used
        """,
        service=procedure.service,
        jurisdiction=procedure.jurisdiction,
        eligibility=procedure.eligibility,
        verified_at=(
            procedure.verified_at.isoformat()
            if procedure.verified_at
            else None
        ),
        status=procedure.status,
        llm_provider_used=procedure.llm_provider_used
    )

    for document in procedure.documents:
        tx.run(
            """
            MATCH (p:Procedure {
                service: $service,
                jurisdiction: $jurisdiction
            })

            MERGE (d:Document {
                id: $id
            })

            SET d.name = $name,
                d.description = $description

            MERGE (p)-[:HAS_DOCUMENT]->(d)
            """,
            service=procedure.service,
            jurisdiction=procedure.jurisdiction,
            id=document.id,
            name=document.name,
            description=document.description
        )

    for step in procedure.steps:
        tx.run(
            """
            MATCH (p:Procedure {
                service: $service,
                jurisdiction: $jurisdiction
            })

            MERGE (s:Step {
                id: $id
            })

            SET s.order = $order,
                s.title = $title,
                s.description = $description,
                s.department = $department,
                s.office = $office,
                s.fee = $fee,
                s.application_url = $application_url

            MERGE (p)-[:HAS_STEP]->(s)
            """,
            service=procedure.service,
            jurisdiction=procedure.jurisdiction,
            id=step.id,
            order=step.order,
            title=step.title,
            description=step.description,
            department=step.department,
            office=step.office,
            fee=step.fee,
            application_url=(
                str(step.application_url)
                if step.application_url
                else None
            )
        )

    for step in procedure.steps:
        for document_id in step.documents:
            tx.run(
                """
                MATCH (s:Step {id: $step_id})
                MATCH (d:Document {id: $document_id})

                MERGE (s)-[:REQUIRES_DOCUMENT]->(d)
                """,
                step_id=step.id,
                document_id=document_id
            )

        for dependency_id in step.depends_on:
            tx.run(
                """
                MATCH (s:Step {id: $step_id})
                MATCH (dependency:Step {id: $dependency_id})

                MERGE (s)-[:DEPENDS_ON]->(dependency)
                """,
                step_id=step.id,
                dependency_id=dependency_id
            )

    for source in procedure.sources:
        tx.run(
            """
            MATCH (p:Procedure {
                service: $service,
                jurisdiction: $jurisdiction
            })

            MERGE (src:Source {
                id: $id
            })

            SET src.title = $title,
                src.url = $url,
                src.domain = $domain,
                src.source_type = $source_type,
                src.verified_at = $verified_at

            MERGE (p)-[:HAS_SOURCE]->(src)
            """,
            service=procedure.service,
            jurisdiction=procedure.jurisdiction,
            id=source.id,
            title=source.title,
            url=str(source.url),
            domain=source.domain,
            source_type=source.source_type,
            verified_at=(
                source.verified_at.isoformat()
                if source.verified_at
                else None
            )
        )