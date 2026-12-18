project = 'syspilot_try'
extensions = ["myst_parser", "sphinx_needs", "sphinxcontrib.mermaid"]
source_suffix = {".rst": "restructuredtext", ".md": "markdown"}
root_doc = "index"
exclude_patterns = ["_build", "changes/*"]
html_theme = "furo"
needs_from_toml = "syspilot_try Ontology/ontology.toml"
