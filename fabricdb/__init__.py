"""Fabric: a brain for AI agents that actually learns."""

__version__ = "0.3.2"

# Lazy-import table: name -> (module_path, attribute_name)
# Open-source engine only — intelligence & connectors are in fabricdb-enterprise.
_LAZY_IMPORTS: dict[str, tuple[str, str]] = {
    # Infrastructure
    "FabricDB": ("fabricdb.infrastructure.fabric_db", "FabricDB"),
    "open": ("fabricdb.infrastructure.fabric_db", "open"),
    # Core types
    "AskResult": ("fabricdb.core.types", "AskResult"),
    "ClaimInput": ("fabricdb.core.types", "ClaimInput"),
    "Claim": ("fabricdb.core.types", "Claim"),
    "ClaimStatus": ("fabricdb.core.types", "ClaimStatus"),
    "ContextFrame": ("fabricdb.core.types", "ContextFrame"),
    "EntitySummary": ("fabricdb.core.types", "EntitySummary"),
    "BatchResult": ("fabricdb.core.types", "BatchResult"),
    "RetractResult": ("fabricdb.core.types", "RetractResult"),
    "QualityReport": ("fabricdb.core.types", "QualityReport"),
    "CascadeResult": ("fabricdb.core.types", "CascadeResult"),
    "DownstreamNode": ("fabricdb.core.types", "DownstreamNode"),
    "KnowledgeHealth": ("fabricdb.core.types", "KnowledgeHealth"),
    "QueryProfile": ("fabricdb.core.types", "QueryProfile"),
    "PathStep": ("fabricdb.core.types", "PathStep"),
    "PathResult": ("fabricdb.core.types", "PathResult"),
    "SchemaDescriptor": ("fabricdb.core.types", "SchemaDescriptor"),
    # New API types (Stage 7)
    "ImpactReport": ("fabricdb.core.types", "ImpactReport"),
    "BlindspotMap": ("fabricdb.core.types", "BlindspotMap"),
    "ConsensusReport": ("fabricdb.core.types", "ConsensusReport"),
    "AuditTrail": ("fabricdb.core.types", "AuditTrail"),
    "DriftReport": ("fabricdb.core.types", "DriftReport"),
    "HypotheticalReport": ("fabricdb.core.types", "HypotheticalReport"),
    # Knowledge-Intelligence API types
    "EvidenceChain": ("fabricdb.core.types", "EvidenceChain"),
    "ConfidenceGap": ("fabricdb.core.types", "ConfidenceGap"),
    "HypothesisVerdict": ("fabricdb.core.types", "HypothesisVerdict"),
    "ConfidenceChange": ("fabricdb.core.types", "ConfidenceChange"),
    "EvolutionReport": ("fabricdb.core.types", "EvolutionReport"),
    "Investigation": ("fabricdb.core.types", "Investigation"),
    "ReasoningHop": ("fabricdb.core.types", "ReasoningHop"),
    "SourceOverlap": ("fabricdb.core.types", "SourceOverlap"),
    "ReasoningChain": ("fabricdb.core.types", "ReasoningChain"),
    # Research types
    "ResearchQuestion": ("fabricdb.core.types", "ResearchQuestion"),
    "ResearchResult": ("fabricdb.core.types", "ResearchResult"),
    "InvestigationReport": ("fabricdb.core.types", "InvestigationReport"),
    "CloseGapsReport": ("fabricdb.core.types", "CloseGapsReport"),
    # Discovery engine types
    "Discovery": ("fabricdb.core.types", "Discovery"),
    "Analogy": ("fabricdb.core.types", "Analogy"),
    # Crown jewels types
    "BeliefChange": ("fabricdb.core.types", "BeliefChange"),
    "KnowledgeDiff": ("fabricdb.core.types", "KnowledgeDiff"),
    "ContradictionSide": ("fabricdb.core.types", "ContradictionSide"),
    "ContradictionAnalysis": ("fabricdb.core.types", "ContradictionAnalysis"),
    "ContradictionReport": ("fabricdb.core.types", "ContradictionReport"),
    "ConnectionLoss": ("fabricdb.core.types", "ConnectionLoss"),
    "ConfidenceShift": ("fabricdb.core.types", "ConfidenceShift"),
    "SimulationReport": ("fabricdb.core.types", "SimulationReport"),
    "Citation": ("fabricdb.core.types", "Citation"),
    "BriefSection": ("fabricdb.core.types", "BriefSection"),
    "KnowledgeBrief": ("fabricdb.core.types", "KnowledgeBrief"),
    "ExplanationStep": ("fabricdb.core.types", "ExplanationStep"),
    "Explanation": ("fabricdb.core.types", "Explanation"),
    "ForecastConnection": ("fabricdb.core.types", "ForecastConnection"),
    "Forecast": ("fabricdb.core.types", "Forecast"),
    "MergeConflict": ("fabricdb.core.types", "MergeConflict"),
    "MergeReport": ("fabricdb.core.types", "MergeReport"),
    # Consensus types
    "JudgeVote": ("fabricdb.core.types", "JudgeVote"),
    "ProviderResponse": ("fabricdb.core.types", "ProviderResponse"),
    "AgentConsensusResult": ("fabricdb.core.types", "AgentConsensusResult"),
    # Consensus engine + chat
    "ConsensusEngine": ("fabricdb.intelligence.consensus", "ConsensusEngine"),
    "MultiChat": ("fabricdb.intelligence.chat", "MultiChat"),
    "BrowserChat": ("fabricdb.intelligence.browser_chat", "BrowserChat"),
    # Connectors (open source — 20 connectors)
    "Connector": ("fabricdb.connectors.base", "Connector"),
    "ConnectorResult": ("fabricdb.connectors.base", "ConnectorResult"),
    "connect": ("fabricdb.connectors", "connect"),
    # Heuristic extractor (open source — no LLM dependencies)
    "HeuristicExtractor": ("fabricdb.intelligence.heuristic_extractor", "HeuristicExtractor"),
}

# Backward-compat alias
SubstrateDB = None  # resolved lazily below

# Enterprise symbols that proxy to fabricdb-enterprise when installed
_ENTERPRISE_IMPORTS: dict[str, tuple[str, str]] = {
    # Intelligence (closed source)
    "CuratorV1": ("fabricdb.intelligence.curator", "CuratorV1"),
    "TextExtractor": ("fabricdb.intelligence.text_extractor", "TextExtractor"),
    "ChatIngestor": ("fabricdb.intelligence.chat_ingestor", "ChatIngestor"),
    "SlackExportReader": ("fabricdb.intelligence.slack_connector", "SlackExportReader"),
    "NoveltyChecker": ("fabricdb.intelligence.novelty", "NoveltyChecker"),
    "ClaimMerger": ("fabricdb.intelligence.novelty", "ClaimMerger"),
    "SmartExtractor": ("fabricdb.intelligence.smart_extractor", "SmartExtractor"),
    "InsightEngineV1": ("fabricdb.intelligence.insight_engine", "InsightEngineV1"),
    "OmicPipeline": ("fabricdb.intelligence.omic_pipeline", "OmicPipeline"),
    # Vocabularies (closed source)
    "register_bio_vocabulary": ("fabricdb.intelligence.bio_vocabulary", "register_bio_vocabulary"),
    "register_devops_vocabulary": (
        "fabricdb.intelligence.devops_vocabulary",
        "register_devops_vocabulary",
    ),
    "register_ml_vocabulary": (
        "fabricdb.intelligence.ml_vocabulary",
        "register_ml_vocabulary",
    ),
    "register_ai_tools_vocabulary": (
        "fabricdb.intelligence.ai_tools_vocabulary",
        "register_ai_tools_vocabulary",
    ),
    # Enterprise service layer
    "Researcher": ("fabricdb_enterprise.researcher", "Researcher"),
    "Client": ("fabricdb_enterprise.client", "Client"),
    "AdminClient": ("fabricdb_enterprise.client", "AdminClient"),
}


def __getattr__(name: str):
    if name in ("AttestDB", "AttestError"):  # rename: keep
        import importlib
        module = ("fabricdb.infrastructure.fabric_db" if name == "AttestDB"
                  else "fabricdb.core.errors")
        # The module warns; the name is not cached here, so every use warns.
        return getattr(importlib.import_module(module), name)
    if name == "SubstrateDB":
        from fabricdb.infrastructure.fabric_db import FabricDB
        globals()["SubstrateDB"] = FabricDB
        return FabricDB
    if name in _LAZY_IMPORTS:
        module_path, attr_name = _LAZY_IMPORTS[name]
        import importlib
        module = importlib.import_module(module_path)
        value = getattr(module, attr_name)
        globals()[name] = value
        return value
    if name in _ENTERPRISE_IMPORTS:
        module_path, attr_name = _ENTERPRISE_IMPORTS[name]
        try:
            import importlib
            module = importlib.import_module(module_path)
            value = getattr(module, attr_name)
            globals()[name] = value
            return value
        except ImportError:
            raise ImportError(
                f"{name} requires closed-source components. "
                f"They ship in Fabric Enterprise (fabricdb-enterprise), which is not on PyPI."
            ) from None
    raise AttributeError(f"module 'fabricdb' has no attribute {name!r}")


__all__ = ["__version__", "SubstrateDB"] + list(_LAZY_IMPORTS.keys())
