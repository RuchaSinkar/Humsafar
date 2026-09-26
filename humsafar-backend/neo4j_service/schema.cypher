CREATE CONSTRAINT procedure_unique IF NOT EXISTS
FOR (p:Procedure)
REQUIRE (p.service, p.jurisdiction) IS UNIQUE;

CREATE CONSTRAINT document_unique IF NOT EXISTS
FOR (d:Document)
REQUIRE d.id IS UNIQUE;

CREATE CONSTRAINT step_unique IF NOT EXISTS
FOR (s:Step)
REQUIRE s.id IS UNIQUE;

CREATE CONSTRAINT source_unique IF NOT EXISTS
FOR (src:Source)
REQUIRE src.id IS UNIQUE;