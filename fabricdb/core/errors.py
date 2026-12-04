"""Exception hierarchy for Attest."""


class FabricError(Exception):
    """Base exception for all Fabric errors."""


class ProvenanceError(FabricError):
    """Missing or invalid provenance."""


class VocabularyError(FabricError):
    """Unknown entity, predicate, or source type."""


class SchemaValidationError(FabricError):
    """Payload doesn't match registered schema."""


class PredicateConstraintError(FabricError):
    """Subject/object types don't match predicate constraints."""


class DuplicateClaimError(FabricError):
    """Content-addressed claim ID already exists."""


class CircularProvenanceError(FabricError):
    """Provenance chain contains cycles."""


class DimensionalityError(FabricError):
    """Embedding dimensionality doesn't match database config."""


class EntityNotFoundError(FabricError):
    """Entity not found in the database."""


class ClaimRejectedByQualityGateError(FabricError):
    """Claim rejected by a quality gate callback during ingestion."""


#: Deprecated name from before the rename to fabricdb, kept for one release.


def __getattr__(name: str):
    if name == "AttestError":  # rename: keep
        import warnings
        warnings.warn("AttestError is renamed FabricError; the old name will be removed in the "
                      "next release.", DeprecationWarning, stacklevel=2)
        return FabricError
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
