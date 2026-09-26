from datetime import datetime

from schemas.models import (
    DocumentRequirement,
    OfficialSource,
    Procedure,
    ProcedureStatus,
    Step,
    SourceType,
)

from neo4j_service.service import save_procedure


def seed_demo_procedures():
    now = datetime.now()

    procedures = [
        Procedure(
            service="domicile_certificate",
            jurisdiction="Maharashtra",
            eligibility="Applicant must be a resident of Maharashtra.",
            documents=[
                DocumentRequirement(
                    id="domicile_doc_1",
                    name="Aadhaar Card",
                    description="Proof of identity and address."
                ),
                DocumentRequirement(
                    id="domicile_doc_2",
                    name="Address Proof",
                    description="Valid proof of residence."
                )
            ],
            steps=[
                Step(
                    id="domicile_step_1",
                    order=1,
                    title="Collect documents",
                    description="Collect the required identity and residence documents.",
                    department="Revenue Department",
                    documents=["domicile_doc_1", "domicile_doc_2"]
                ),
                Step(
                    id="domicile_step_2",
                    order=2,
                    title="Submit application",
                    description="Submit the domicile certificate application through the official portal.",
                    department="Revenue Department",
                    depends_on=["domicile_step_1"]
                ),
                Step(
                    id="domicile_step_3",
                    order=3,
                    title="Verification",
                    description="The submitted documents and residence details are verified.",
                    department="Revenue Department",
                    depends_on=["domicile_step_2"]
                )
            ],
            sources=[
                OfficialSource(
                    id="domicile_src_1",
                    title="Maharashtra Government Portal",
                    url="https://www.maharashtra.gov.in",
                    domain="maharashtra.gov.in",
                    source_type=SourceType.STATE_PORTAL,
                    verified_at=now
                )
            ],
            verified_at=now,
            status=ProcedureStatus.DEMO
        ),

        Procedure(
            service="income_certificate",
            jurisdiction="Maharashtra",
            eligibility="Applicant must provide valid income-related information and supporting documents.",
            documents=[
                DocumentRequirement(
                    id="income_doc_1",
                    name="Aadhaar Card",
                    description="Proof of identity."
                ),
                DocumentRequirement(
                    id="income_doc_2",
                    name="Income Proof",
                    description="Document supporting the declared income."
                )
            ],
            steps=[
                Step(
                    id="income_step_1",
                    order=1,
                    title="Prepare documents",
                    description="Collect identity and income proof documents.",
                    department="Revenue Department",
                    documents=["income_doc_1", "income_doc_2"]
                ),
                Step(
                    id="income_step_2",
                    order=2,
                    title="Submit application",
                    description="Submit the income certificate application.",
                    department="Revenue Department",
                    depends_on=["income_step_1"]
                ),
                Step(
                    id="income_step_3",
                    order=3,
                    title="Document verification",
                    description="Authorities verify the submitted income information.",
                    department="Revenue Department",
                    depends_on=["income_step_2"]
                )
            ],
            sources=[
                OfficialSource(
                    id="income_src_1",
                    title="Maharashtra Government Portal",
                    url="https://www.maharashtra.gov.in",
                    domain="maharashtra.gov.in",
                    source_type=SourceType.STATE_PORTAL,
                    verified_at=now
                )
            ],
            verified_at=now,
            status=ProcedureStatus.DEMO
        ),

        Procedure(
            service="caste_certificate",
            jurisdiction="Maharashtra",
            eligibility="Applicant must provide documents establishing caste identity and supporting information.",
            documents=[
                DocumentRequirement(
                    id="caste_doc_1",
                    name="Aadhaar Card",
                    description="Proof of identity."
                ),
                DocumentRequirement(
                    id="caste_doc_2",
                    name="Caste Proof",
                    description="Document supporting the applicant's caste claim."
                )
            ],
            steps=[
                Step(
                    id="caste_step_1",
                    order=1,
                    title="Collect documents",
                    description="Collect identity and caste-related supporting documents.",
                    department="Revenue Department",
                    documents=["caste_doc_1", "caste_doc_2"]
                ),
                Step(
                    id="caste_step_2",
                    order=2,
                    title="Submit application",
                    description="Submit the caste certificate application.",
                    department="Revenue Department",
                    depends_on=["caste_step_1"]
                ),
                Step(
                    id="caste_step_3",
                    order=3,
                    title="Verification",
                    description="The submitted documents are reviewed and verified.",
                    department="Revenue Department",
                    depends_on=["caste_step_2"]
                )
            ],
            sources=[
                OfficialSource(
                    id="caste_src_1",
                    title="Maharashtra Government Portal",
                    url="https://www.maharashtra.gov.in",
                    domain="maharashtra.gov.in",
                    source_type=SourceType.STATE_PORTAL,
                    verified_at=now
                )
            ],
            verified_at=now,
            status=ProcedureStatus.DEMO
        ),

        Procedure(
            service="birth_certificate",
            jurisdiction="Maharashtra",
            eligibility="Birth must be registered with the relevant local authority.",
            documents=[
                DocumentRequirement(
                    id="birth_doc_1",
                    name="Hospital Birth Record",
                    description="Record issued by the hospital or medical institution."
                ),
                DocumentRequirement(
                    id="birth_doc_2",
                    name="Parent Identity Proof",
                    description="Identity proof of the parent or guardian."
                )
            ],
            steps=[
                Step(
                    id="birth_step_1",
                    order=1,
                    title="Collect birth records",
                    description="Obtain the relevant birth and parent identity documents.",
                    department="Municipal Corporation",
                    documents=["birth_doc_1", "birth_doc_2"]
                ),
                Step(
                    id="birth_step_2",
                    order=2,
                    title="Register birth",
                    description="Submit the birth registration request to the relevant authority.",
                    department="Municipal Corporation",
                    depends_on=["birth_step_1"]
                ),
                Step(
                    id="birth_step_3",
                    order=3,
                    title="Receive certificate",
                    description="The birth certificate is issued after verification.",
                    department="Municipal Corporation",
                    depends_on=["birth_step_2"]
                )
            ],
            sources=[
                OfficialSource(
                    id="birth_src_1",
                    title="Maharashtra Government Portal",
                    url="https://www.maharashtra.gov.in",
                    domain="maharashtra.gov.in",
                    source_type=SourceType.STATE_PORTAL,
                    verified_at=now
                )
            ],
            verified_at=now,
            status=ProcedureStatus.DEMO
        ),

        Procedure(
            service="aadhaar_address_update",
            jurisdiction="Maharashtra",
            eligibility="Aadhaar holders can request an address update using an accepted address proof.",
            documents=[
                DocumentRequirement(
                    id="aadhaar_doc_1",
                    name="Aadhaar Card",
                    description="Existing Aadhaar identification."
                ),
                DocumentRequirement(
                    id="aadhaar_doc_2",
                    name="Address Proof",
                    description="Valid proof of the new address."
                )
            ],
            steps=[
                Step(
                    id="aadhaar_step_1",
                    order=1,
                    title="Prepare address proof",
                    description="Obtain an accepted document showing the new address.",
                    documents=["aadhaar_doc_2"]
                ),
                Step(
                    id="aadhaar_step_2",
                    order=2,
                    title="Submit update request",
                    description="Submit the Aadhaar address update request using the appropriate UIDAI channel.",
                    depends_on=["aadhaar_step_1"],
                    documents=["aadhaar_doc_1", "aadhaar_doc_2"]
                ),
                Step(
                    id="aadhaar_step_3",
                    order=3,
                    title="Verification",
                    description="The submitted information is verified before the address is updated.",
                    depends_on=["aadhaar_step_2"]
                )
            ],
            sources=[
                OfficialSource(
                    id="aadhaar_src_1",
                    title="UIDAI Official Portal",
                    url="https://uidai.gov.in",
                    domain="uidai.gov.in",
                    source_type=SourceType.GOVERNMENT_PORTAL,
                    verified_at=now
                )
            ],
            verified_at=now,
            status=ProcedureStatus.DEMO
        ),

        Procedure(
            service="driving_license",
            jurisdiction="Maharashtra",
            eligibility="Applicant must satisfy the applicable driving licence eligibility requirements.",
            documents=[
                DocumentRequirement(
                    id="license_doc_1",
                    name="Aadhaar Card",
                    description="Proof of identity."
                ),
                DocumentRequirement(
                    id="license_doc_2",
                    name="Address Proof",
                    description="Proof of residence."
                ),
                DocumentRequirement(
                    id="license_doc_3",
                    name="Learner Licence",
                    description="Required prior licence document where applicable."
                )
            ],
            steps=[
                Step(
                    id="license_step_1",
                    order=1,
                    title="Prepare documents",
                    description="Collect identity, address and licence-related documents.",
                    documents=[
                        "license_doc_1",
                        "license_doc_2",
                        "license_doc_3"
                    ]
                ),
                Step(
                    id="license_step_2",
                    order=2,
                    title="Submit application",
                    description="Submit the driving licence application through the official transport portal.",
                    department="Transport Department",
                    depends_on=["license_step_1"]
                ),
                Step(
                    id="license_step_3",
                    order=3,
                    title="Driving test",
                    description="Complete the applicable driving test.",
                    department="Regional Transport Office",
                    depends_on=["license_step_2"]
                ),
                Step(
                    id="license_step_4",
                    order=4,
                    title="Licence issuance",
                    description="The driving licence is issued after successful verification and completion of requirements.",
                    department="Transport Department",
                    depends_on=["license_step_3"]
                )
            ],
            sources=[
                OfficialSource(
                    id="license_src_1",
                    title="Parivahan Sewa",
                    url="https://parivahan.gov.in",
                    domain="parivahan.gov.in",
                    source_type=SourceType.GOVERNMENT_PORTAL,
                    verified_at=now
                )
            ],
            verified_at=now,
            status=ProcedureStatus.DEMO
        )
    ]

    for procedure in procedures:
        save_procedure(procedure)


if __name__ == "__main__":
    seed_demo_procedures()