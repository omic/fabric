"""Entity Resolution Engine — cross-source entity matching, unified index, and change detection.

The LLM-assisted matcher ``AIMatcher`` lives at
``fabricdb.intelligence.ai_matcher`` and is not re-exported here to
keep this package free of LLM SDK dependencies.
"""

from __future__ import annotations

from fabricdb.resolution.change_detector import ChangeSet, SyncManager, detect_changes
from fabricdb.resolution.entity_index import EntityIndex, UnifiedEntity
from fabricdb.resolution.ingestion_hook import IngestionHook
from fabricdb.resolution.matcher import (
    DomainMatcher,
    EntityMatcher,
    ExactMatcher,
    FuzzyNameMatcher,
    MatchCandidate,
)
from fabricdb.resolution.materialized_views import MaterializedViewManager

__all__ = [
    "ChangeSet",
    "DomainMatcher",
    "EntityIndex",
    "EntityMatcher",
    "ExactMatcher",
    "FuzzyNameMatcher",
    "IngestionHook",
    "MatchCandidate",
    "MaterializedViewManager",
    "SyncManager",
    "UnifiedEntity",
    "detect_changes",
]
