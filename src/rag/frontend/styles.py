"""
Centralized design tokens and global CSS for the RAG Intelligence workspace.
Visual direction: flat, editorial developer tool (warm neutral paper canvas,
hairline borders, tabular monospace metrics, dot-indicator statuses, zero
generic SaaS shadows or pastel rainbow pills).
"""

GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap');

:root {
    --bg: #F7F6F3;
    --surface: #FFFFFF;
    --surface-subtle: #F1F0EC;
    --sidebar-bg: #EFECE6;

    --ink: #141413;
    --ink-secondary: #4A4A45;
    --muted: #6F6E68;

    --border: #E2E0D8;
    --border-strong: #CAC7BC;

    --accent: #141413;
    --accent-hover: #2C2C29;
    --accent-ink: #FFFFFF;

    --success: #1F6F43;
    --warning: #9A5B13;
    --error: #A62626;
    --info: #1E4E79;

    --radius-sm: 4px;
    --radius-md: 6px;
    --radius-lg: 8px;

    --font-sans: 'IBM Plex Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    --font-mono: 'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, monospace;
}

html, body, [class*="css"] {
    font-family: var(--font-sans);
    color: var(--ink);
    -webkit-font-smoothing: antialiased;
}

/* Canvas & Sidebar */
.stApp {
    background-color: var(--bg);
}

[data-testid="stSidebar"] {
    background-color: var(--sidebar-bg);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] hr {
    margin: 1rem 0;
    border-color: var(--border);
}

/* Typography Hierarchy */
.page-title {
    font-size: 1.5rem;
    font-weight: 600;
    color: var(--ink);
    margin-bottom: 0.25rem;
    letter-spacing: -0.025em;
    text-wrap: balance;
}

.page-subtitle {
    font-size: 0.92rem;
    color: var(--muted);
    margin-bottom: 1.75rem;
    line-height: 1.5;
    max-width: 65ch;
}

.section-title {
    font-size: 0.95rem;
    font-weight: 600;
    color: var(--ink);
    letter-spacing: -0.01em;
    margin-top: 1.25rem;
    margin-bottom: 0.75rem;
}

/* Flat Editorial Container (replaces heavy shadowed card boxes) */
.enterprise-card {
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-md);
    padding: 1.15rem 1.35rem;
    margin-bottom: 0.85rem;
    transition: border-color 150ms ease-out;
}

.enterprise-card:hover {
    border-color: var(--border-strong);
}

/* Minimal Dot-Indicator Status Badges */
.status-badge {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.2rem 0.5rem;
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 500;
    letter-spacing: 0.01em;
    border-radius: var(--radius-sm);
    background-color: var(--surface-subtle);
    color: var(--ink-secondary);
    border: 1px solid var(--border);
    line-height: 1;
}

.status-badge::before {
    content: "";
    width: 6px;
    height: 6px;
    border-radius: 50%;
    background-color: var(--muted);
    flex-shrink: 0;
}

.badge-success {
    color: var(--ink);
}
.badge-success::before {
    background-color: var(--success);
}

.badge-warning {
    color: var(--ink);
}
.badge-warning::before {
    background-color: var(--warning);
}

.badge-error {
    color: var(--ink);
}
.badge-error::before {
    background-color: var(--error);
}

.badge-info {
    color: var(--ink);
}
.badge-info::before {
    background-color: var(--info);
}

.badge-neutral {
    color: var(--muted);
}

/* Citation & Evidence Block */
.citation-box {
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-left: 2px solid var(--ink);
    border-radius: var(--radius-sm);
    padding: 0.85rem 1rem;
    margin-bottom: 0.65rem;
}

.citation-header {
    display: flex;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.4rem;
    font-family: var(--font-mono);
    font-size: 0.78rem;
}

.citation-snippet {
    font-size: 0.86rem;
    color: var(--ink-secondary);
    line-height: 1.55;
    background-color: var(--bg);
    padding: 0.6rem 0.75rem;
    border-radius: var(--radius-sm);
    border: 1px solid var(--border);
    margin-top: 0.4rem;
    max-width: 72ch;
}

/* KPI / Metrics — hairline top divider, tabular monospace values */
.kpi-container {
    background-color: transparent;
    border-top: 1px solid var(--border-strong);
    padding: 0.85rem 0 0.5rem 0;
}

.kpi-label {
    font-family: var(--font-mono);
    font-size: 0.72rem;
    font-weight: 500;
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 0.35rem;
}

.kpi-value {
    font-family: var(--font-mono);
    font-size: 1.7rem;
    font-weight: 600;
    color: var(--ink);
    font-variant-numeric: tabular-nums;
    line-height: 1.1;
    letter-spacing: -0.03em;
}

.kpi-subtitle {
    font-size: 0.8rem;
    color: var(--muted);
    margin-top: 0.35rem;
}

/* Empty State */
.empty-state {
    text-align: center;
    padding: 2.5rem 1.5rem;
    background-color: var(--surface);
    border: 1px dashed var(--border-strong);
    border-radius: var(--radius-md);
    margin: 1rem 0;
}

.empty-state-icon {
    font-size: 1.75rem;
    color: var(--muted);
    margin-bottom: 0.5rem;
}

.empty-state-title {
    font-size: 1rem;
    font-weight: 600;
    color: var(--ink);
    margin-bottom: 0.25rem;
}

.empty-state-desc {
    font-size: 0.88rem;
    color: var(--muted);
    max-width: 420px;
    margin: 0 auto 1rem auto;
    line-height: 1.5;
}

/* Upload Dropzone */
.upload-dropzone-header {
    border: 1px dashed var(--border-strong);
    border-radius: var(--radius-md);
    background-color: var(--surface);
    padding: 2rem 1.5rem;
    text-align: center;
    margin-bottom: 1rem;
    transition: border-color 150ms ease-out, background-color 150ms ease-out;
}

.upload-dropzone-header:hover {
    border-color: var(--ink);
    background-color: var(--surface-subtle);
}

.upload-dropzone-icon {
    font-size: 2rem;
    color: var(--ink);
    margin-bottom: 0.5rem;
    line-height: 1;
}

.upload-dropzone-title {
    font-size: 1rem;
    font-weight: 600;
    color: var(--ink);
    margin-bottom: 0.25rem;
}

.upload-dropzone-subtitle {
    font-size: 0.86rem;
    color: var(--muted);
    margin-bottom: 0.5rem;
}

.upload-dropzone-specs {
    font-family: var(--font-mono);
    font-size: 0.74rem;
    color: var(--muted);
    display: flex;
    justify-content: center;
    gap: 1rem;
    margin-top: 0.5rem;
}

/* File Staging Row */
.staged-file-card {
    background-color: var(--surface);
    border: 1px solid var(--border);
    border-radius: var(--radius-sm);
    padding: 0.75rem 1rem;
    margin-bottom: 0.45rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
}

.staged-file-info {
    display: flex;
    align-items: center;
    gap: 0.75rem;
}

.staged-file-name {
    font-weight: 500;
    color: var(--ink);
    font-size: 0.88rem;
}

.staged-file-meta {
    font-family: var(--font-mono);
    font-size: 0.76rem;
    color: var(--muted);
    font-variant-numeric: tabular-nums;
}

/* Buttons */
button[kind="primary"] {
    background-color: var(--accent) !important;
    border: 1px solid var(--accent) !important;
    color: var(--accent-ink) !important;
    border-radius: var(--radius-sm) !important;
    font-weight: 500 !important;
    transition: background-color 150ms ease-out, border-color 150ms ease-out, transform 120ms ease-out !important;
}

button[kind="primary"]:hover {
    background-color: var(--accent-hover) !important;
    border-color: var(--accent-hover) !important;
}

button[kind="primary"]:active {
    transform: scale(0.98) !important;
}

button[kind="secondary"] {
    background-color: var(--surface) !important;
    border: 1px solid var(--border) !important;
    color: var(--ink) !important;
    border-radius: var(--radius-sm) !important;
    font-weight: 500 !important;
    transition: background-color 150ms ease-out, border-color 150ms ease-out !important;
}

button[kind="secondary"]:hover {
    background-color: var(--surface-subtle) !important;
    border-color: var(--border-strong) !important;
}
</style>
"""
