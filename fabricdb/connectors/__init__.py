"""Connector interface for ingesting data from external systems into Attest."""

from __future__ import annotations

import importlib

from fabricdb.connectors.base import (
    Connector,
    ConnectorResult,
    HybridConnector,
    QueryConnector,
    StructuredConnector,
    TextConnector,
)

# Lazy registry: name -> (module_path, class_name)
# Open-source connectors only. Enterprise connectors (Salesforce, ServiceNow,
# Jira, Confluence, Teams, Zendesk, SharePoint, Box, Zoho, DSI) are available
# in fabricdb-enterprise.
CONNECTOR_REGISTRY: dict[str, tuple[str, str]] = {
    # Chat
    "slack": ("fabricdb.connectors.slack", "SlackConnector"),
    # Email
    "gmail": ("fabricdb.connectors.gmail", "GmailConnector"),
    # Docs
    "gdocs": ("fabricdb.connectors.gdocs", "GDocsConnector"),
    "notion": ("fabricdb.connectors.notion", "NotionConnector"),
    # Databases
    "postgres": ("fabricdb.connectors.postgres", "PostgresConnector"),
    "mysql": ("fabricdb.connectors.mysql", "MySQLConnector"),
    "mssql": ("fabricdb.connectors.mssql", "MSSQLConnector"),
    "sqlite": ("fabricdb.connectors.sqlite", "SQLiteConnector"),
    "mongodb": ("fabricdb.connectors.mongodb", "MongoDBConnector"),
    # Search / Storage
    "elasticsearch": ("fabricdb.connectors.elasticsearch", "ElasticsearchConnector"),
    "s3": ("fabricdb.connectors.s3", "S3Connector"),
    "csv": ("fabricdb.connectors.csv_connector", "CSVConnector"),
    "http": ("fabricdb.connectors.http_connector", "HTTPConnector"),
    # Dev tools
    "github": ("fabricdb.connectors.github", "GitHubConnector"),
    "linear": ("fabricdb.connectors.linear", "LinearConnector"),
    "pagerduty": ("fabricdb.connectors.pagerduty", "PagerDutyConnector"),
    # Productivity
    "google_sheets": ("fabricdb.connectors.google_sheets", "GoogleSheetsConnector"),
    "gdrive": ("fabricdb.connectors.gdrive", "GDriveConnector"),
    "airtable": ("fabricdb.connectors.airtable", "AirtableConnector"),
    # CRM
    "hubspot": ("fabricdb.connectors.hubspot", "HubSpotConnector"),
}


def connect(name: str, **kwargs) -> Connector:
    """Instantiate a connector by name.

    Args:
        name: Connector name (e.g. "slack", "postgres", "notion").
        **kwargs: Passed to the connector constructor.

    Returns:
        A :class:`Connector` instance ready for ``.run(db)``.

    Raises:
        KeyError: If *name* is not in the registry.
    """
    if name not in CONNECTOR_REGISTRY:
        available = ", ".join(sorted(CONNECTOR_REGISTRY))
        raise KeyError(f"Unknown connector {name!r}. Available: {available}")
    module_path, class_name = CONNECTOR_REGISTRY[name]
    module = importlib.import_module(module_path)
    cls = getattr(module, class_name)
    return cls(**kwargs)


__all__ = [
    "Connector",
    "ConnectorResult",
    "CONNECTOR_REGISTRY",
    "HybridConnector",
    "QueryConnector",
    "StructuredConnector",
    "TextConnector",
    "connect",
]
