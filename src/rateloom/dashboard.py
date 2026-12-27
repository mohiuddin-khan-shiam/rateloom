"""Zero-dependency static dark-mode HTML dashboard generator for rateloom."""

from __future__ import annotations

import html
import json
import statistics
from pathlib import Path

from rateloom import __version__
from rateloom.models import ModelSpec


def _safe_json_for_script(data: object) -> str:
    """Serialize JSON safely for inline <script> embedding without breaking out of tags."""
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    return (
        raw.replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def render_dashboard_html(
    models: list[ModelSpec],
    *,
    generated_at: str,
    source: str,
    diff_summary: str | None = None,
) -> str:
    """Render a self-contained, zero-CDN, dark/light-capable HTML dashboard."""
    ordered = sorted(models, key=lambda m: (m.provider, m.id))
    providers = sorted({m.provider for m in ordered})
    free_count = sum(1 for m in ordered if m.is_free)
    paid_prompt = [m.prompt_price_per_m for m in ordered if not m.is_free]
    median_prompt = f"${statistics.median(paid_prompt):.2f}" if paid_prompt else "$0.00"
    max_ctx = max((m.context_length for m in ordered), default=0)
    max_ctx_label = (
        f"{max_ctx / 1_000_000:.1f}M".replace(".0M", "M")
        if max_ctx >= 1_000_000
        else f"{max_ctx // 1_000}K"
        if max_ctx >= 1_000
        else str(max_ctx)
    )

    payload = [
        {
            "id": m.id,
            "provider": m.provider,
            "name": m.name,
            "context_length": m.context_length,
            "max_output_tokens": m.max_output_tokens,
            "prompt": m.prompt_price_per_m,
            "completion": m.completion_price_per_m,
            "blended": m.blended_price_per_m,
            "modality": m.modality,
            "tools": m.supports_tools,
            "vision": m.supports_vision,
            "reasoning": m.supports_reasoning,
            "structured": m.supports_structured_output,
            "is_free": m.is_free,
        }
        for m in ordered
    ]

    esc_generated = html.escape(generated_at, quote=True)
    esc_source = html.escape(source, quote=True)
    esc_version = html.escape(__version__, quote=True)

    provider_options = "\n".join(
        f'<option value="{html.escape(p, quote=True)}">{html.escape(p)}</option>' for p in providers
    )

    fixture_banner = ""
    if "offline-sample-fixture" in source:
        fixture_banner = (
            '<div class="notice-banner" role="status">'
            "Offline sample fixture loaded for local verification. Run "
            "<code>rateloom sync --build-site --write-catalog</code> with network access "
            "to populate live OpenRouter pricing."
            "</div>"
        )

    diff_block = ""
    if diff_summary:
        diff_block = (
            '<section class="card diff-card">'
            "<h2>Latest Snapshot Diff</h2>"
            f"<p>{html.escape(diff_summary)}</p>"
            "</section>"
        )

    embedded_json = _safe_json_for_script(payload)

    return f"""<!DOCTYPE html>
<html lang="en" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>rateloom — LLM API Pricing &amp; Capability Tracker</title>
  <style>
    :root {{
      --bg: #0b1020;
      --bg-elev: #121a30;
      --bg-card: #161f38;
      --bg-hover: #1d2847;
      --border: #263357;
      --text: #e8edf7;
      --muted: #93a1be;
      --accent: #38bdf8;
      --accent-soft: rgba(56, 189, 248, 0.14);
      --green: #34d399;
      --green-soft: rgba(52, 211, 153, 0.15);
      --amber: #fbbf24;
      --amber-soft: rgba(251, 191, 36, 0.14);
      --violet: #a78bfa;
      --violet-soft: rgba(167, 139, 250, 0.16);
      --radius: 12px;
      --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
      --sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    }}
    [data-theme="light"] {{
      --bg: #f6f8fc;
      --bg-elev: #eef2f8;
      --bg-card: #ffffff;
      --bg-hover: #f1f5fb;
      --border: #d7e0ee;
      --text: #0f172a;
      --muted: #475569;
      --accent: #0284c7;
      --accent-soft: rgba(2, 132, 199, 0.12);
      --green: #059669;
      --green-soft: rgba(5, 150, 105, 0.12);
      --amber: #b45309;
      --amber-soft: rgba(180, 83, 9, 0.12);
      --violet: #6d28d9;
      --violet-soft: rgba(109, 40, 217, 0.12);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: var(--sans);
      background: var(--bg);
      color: var(--text);
      line-height: 1.5;
    }}
    .container {{
      max-width: 1320px;
      margin: 0 auto;
      padding: 24px 20px 48px;
    }}
    header {{
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      margin-bottom: 20px;
      padding-bottom: 16px;
      border-bottom: 1px solid var(--border);
    }}
    .brand h1 {{
      margin: 0;
      font-size: 1.6rem;
      letter-spacing: -0.02em;
    }}
    .brand p {{
      margin: 4px 0 0;
      color: var(--muted);
      font-size: 0.92rem;
    }}
    .header-actions {{
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .meta-pill {{
      font-family: var(--mono);
      font-size: 0.78rem;
      color: var(--muted);
      background: var(--bg-card);
      border: 1px solid var(--border);
      padding: 6px 10px;
      border-radius: 999px;
    }}
    button.btn {{
      background: var(--bg-card);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 7px 12px;
      font-size: 0.85rem;
      cursor: pointer;
    }}
    button.btn:hover {{
      background: var(--bg-hover);
      border-color: var(--accent);
    }}
    .notice-banner {{
      background: var(--amber-soft);
      border: 1px solid var(--amber);
      color: var(--text);
      border-radius: var(--radius);
      padding: 12px 14px;
      margin-bottom: 18px;
      font-size: 0.9rem;
    }}
    .notice-banner code {{
      font-family: var(--mono);
      font-size: 0.84rem;
    }}
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 12px;
      margin-bottom: 18px;
    }}
    .card {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 14px 16px;
    }}
    .kpi-label {{
      font-size: 0.76rem;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--muted);
    }}
    .kpi-value {{
      font-family: var(--mono);
      font-size: 1.5rem;
      font-weight: 700;
      margin-top: 4px;
    }}
    .diff-card {{
      margin-bottom: 18px;
    }}
    .diff-card h2 {{
      margin: 0 0 6px;
      font-size: 1rem;
    }}
    .diff-card p {{
      margin: 0;
      color: var(--muted);
      font-family: var(--mono);
      font-size: 0.86rem;
    }}
    .panel-grid {{
      display: grid;
      grid-template-columns: 1.5fr 1fr;
      gap: 14px;
      margin-bottom: 18px;
    }}
    @media (max-width: 960px) {{
      .panel-grid {{ grid-template-columns: 1fr; }}
    }}
    .panel-title {{
      margin: 0 0 12px;
      font-size: 0.95rem;
      font-weight: 600;
    }}
    .controls {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
      gap: 10px;
      margin-bottom: 12px;
    }}
    label.field {{
      display: flex;
      flex-direction: column;
      gap: 4px;
      font-size: 0.78rem;
      color: var(--muted);
    }}
    input[type="text"], input[type="number"], select {{
      background: var(--bg-elev);
      color: var(--text);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 7px 10px;
      font-size: 0.88rem;
      width: 100%;
    }}
    input:focus, select:focus {{
      outline: 2px solid var(--accent);
      outline-offset: 1px;
    }}
    .checks {{
      display: flex;
      flex-wrap: wrap;
      gap: 12px;
      align-items: center;
      font-size: 0.85rem;
    }}
    .checks label {{
      display: inline-flex;
      align-items: center;
      gap: 5px;
      cursor: pointer;
    }}
    .calc-note {{
      margin-top: 8px;
      font-size: 0.78rem;
      color: var(--muted);
    }}
    .table-wrap {{
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      overflow-x: auto;
    }}
    .table-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 10px 14px;
      border-bottom: 1px solid var(--border);
      font-size: 0.85rem;
      color: var(--muted);
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.88rem;
    }}
    th, td {{
      padding: 10px 12px;
      border-bottom: 1px solid var(--border);
      text-align: left;
      white-space: nowrap;
    }}
    th.num, td.num {{
      text-align: right;
      font-family: var(--mono);
      font-variant-numeric: tabular-nums;
    }}
    th.sortable {{
      cursor: pointer;
      user-select: none;
    }}
    th.sortable:hover {{
      color: var(--accent);
    }}
    tbody tr:hover {{
      background: var(--bg-hover);
    }}
    tbody tr:last-child td {{
      border-bottom: none;
    }}
    .model-id {{
      font-family: var(--mono);
      font-size: 0.82rem;
      color: var(--accent);
    }}
    .model-name {{
      display: block;
      font-size: 0.76rem;
      color: var(--muted);
      max-width: 280px;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .badge {{
      display: inline-block;
      padding: 2px 7px;
      border-radius: 999px;
      font-size: 0.72rem;
      font-weight: 600;
      margin-right: 4px;
      border: 1px solid transparent;
    }}
    .badge-free {{
      background: var(--green-soft);
      color: var(--green);
      border-color: var(--green);
    }}
    .badge-cap {{ background: var(--accent-soft); color: var(--accent); }}
    .badge-reason {{ background: var(--violet-soft); color: var(--violet); }}
    .empty-state {{
      text-align: center;
      color: var(--muted);
      padding: 28px 16px;
    }}
    footer {{
      margin-top: 22px;
      color: var(--muted);
      font-size: 0.82rem;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 8px;
    }}
    footer a {{
      color: var(--accent);
      text-decoration: none;
    }}
    footer a:hover {{ text-decoration: underline; }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="brand">
        <h1>rateloom</h1>
        <p>Living LLM API pricing, context-window, and capability diff tracker</p>
      </div>
      <div class="header-actions">
        <span class="meta-pill">v{esc_version} &middot; {esc_source} &middot; {esc_generated}</span>
        <button id="themeToggle" class="btn" type="button" aria-label="Toggle color theme">
          Light mode
        </button>
      </div>
    </header>

    {fixture_banner}
    {diff_block}

    <section class="kpi-grid" aria-label="Catalog summary metrics">
      <div class="card">
        <div class="kpi-label">Models Tracked</div>
        <div class="kpi-value">{len(ordered)}</div>
      </div>
      <div class="card">
        <div class="kpi-label">Providers</div>
        <div class="kpi-value">{len(providers)}</div>
      </div>
      <div class="card">
        <div class="kpi-label">Free Models</div>
        <div class="kpi-value">{free_count}</div>
      </div>
      <div class="card">
        <div class="kpi-label">Median Input $/1M (Paid)</div>
        <div class="kpi-value">{median_prompt}</div>
      </div>
      <div class="card">
        <div class="kpi-label">Largest Context</div>
        <div class="kpi-value">{max_ctx_label}</div>
      </div>
    </section>

    <section class="panel-grid">
      <div class="card">
        <h2 class="panel-title">Filter Models</h2>
        <div class="controls">
          <label class="field">
            Search
            <input id="searchInput" type="text" placeholder="e.g. claude, llama, deepseek">
          </label>
          <label class="field">
            Provider
            <select id="providerFilter">
              <option value="">All providers</option>
              {provider_options}
            </select>
          </label>
          <label class="field">
            Min Context (tokens)
            <input id="minContextInput" type="number" min="0" step="1000" value="0">
          </label>
        </div>
        <div class="checks">
          <label><input id="freeFilter" type="checkbox"> Free only</label>
          <label><input id="toolsFilter" type="checkbox"> Tools</label>
          <label><input id="visionFilter" type="checkbox"> Vision</label>
          <label><input id="reasoningFilter" type="checkbox"> Reasoning</label>
          <label><input id="structuredFilter" type="checkbox"> Structured JSON</label>
          <button id="resetFilters" class="btn" type="button">Reset</button>
        </div>
      </div>

      <div class="card">
        <h2 class="panel-title">Inline Cost Calculator</h2>
        <div class="controls">
          <label class="field">
            Prompt tokens / req
            <input id="calcPrompt" type="number" min="0" step="100" value="2000">
          </label>
          <label class="field">
            Output tokens / req
            <input id="calcCompletion" type="number" min="0" step="50" value="500">
          </label>
          <label class="field">
            Requests / day
            <input id="calcRpd" type="number" min="0" step="100" value="1000">
          </label>
          <label class="field">
            Cache hit rate (0-1)
            <input id="calcCache" type="number" min="0" max="1" step="0.1" value="0">
          </label>
        </div>
        <div class="calc-note">
          Monthly estimate = 30 days. When cache hit rate &gt; 0, applies an illustrative 50%
          prompt-token cache discount.
        </div>
      </div>
    </section>

    <section class="table-wrap" aria-label="Model pricing table">
      <div class="table-bar">
        <span id="resultCount">Loading models...</span>
        <span id="sortIndicator">Sorted by blended price (asc)</span>
      </div>
      <table>
        <thead>
          <tr>
            <th class="sortable" data-sort="id">Model</th>
            <th class="sortable" data-sort="provider">Provider</th>
            <th class="sortable num" data-sort="context_length">Context</th>
            <th class="sortable num" data-sort="prompt">Input $/1M</th>
            <th class="sortable num" data-sort="completion">Output $/1M</th>
            <th class="sortable num" data-sort="blended">Blended $/1M</th>
            <th class="sortable num" data-sort="est_monthly">Est. $/Month</th>
            <th>Capabilities</th>
          </tr>
        </thead>
        <tbody id="modelRows"></tbody>
      </table>
    </section>

    <footer>
      <span>
        Zero-CDN static dashboard generated by <strong>rateloom</strong>.
        All prices in USD per 1M tokens.
      </span>
      <span>
        MIT License &middot;
        <a href="https://github.com/mohiuddin-khan-shiam/rateloom">
          mohiuddin-khan-shiam/rateloom
        </a>
      </span>
    </footer>
  </div>

  <script id="rateloom-data" type="application/json">{embedded_json}</script>
  <script>
    (function () {{
      "use strict";
      var rawModels = JSON.parse(document.getElementById("rateloom-data").textContent || "[]");
      var state = {{ sortKey: "blended", sortDir: "asc" }};

      var elSearch = document.getElementById("searchInput");
      var elProvider = document.getElementById("providerFilter");
      var elMinCtx = document.getElementById("minContextInput");
      var elFree = document.getElementById("freeFilter");
      var elTools = document.getElementById("toolsFilter");
      var elVision = document.getElementById("visionFilter");
      var elReasoning = document.getElementById("reasoningFilter");
      var elStructured = document.getElementById("structuredFilter");
      var elReset = document.getElementById("resetFilters");

      var elPrompt = document.getElementById("calcPrompt");
      var elCompletion = document.getElementById("calcCompletion");
      var elRpd = document.getElementById("calcRpd");
      var elCache = document.getElementById("calcCache");

      var elRows = document.getElementById("modelRows");
      var elCount = document.getElementById("resultCount");
      var elSortInfo = document.getElementById("sortIndicator");
      var elTheme = document.getElementById("themeToggle");

      function escapeHtml(value) {{
        return String(value == null ? "" : value)
          .replace(/&/g, "&amp;")
          .replace(/</g, "&lt;")
          .replace(/>/g, "&gt;")
          .replace(/"/g, "&quot;")
          .replace(/'/g, "&#39;");
      }}

      function fmtPrice(val) {{
        if (val === 0) return "Free";
        if (val < 0.01) return "$" + val.toFixed(5);
        if (val < 1) return "$" + val.toFixed(4).replace(/0+$/, "").replace(/\\.$/, "");
        return "$" + val.toFixed(2);
      }}

      function fmtMonthly(val) {{
        if (val === 0) return "$0.00";
        if (val < 0.01) return "<$0.01";
        return "$" + val.toLocaleString(undefined, {{
          minimumFractionDigits: 2,
          maximumFractionDigits: 2
        }});
      }}

      function fmtCtx(n) {{
        if (n >= 1000000) return (n / 1000000).toFixed(1).replace(/\\.0$/, "") + "M";
        if (n >= 1000) return Math.round(n / 1000) + "K";
        return String(n);
      }}

      function clamp(num, lo, hi) {{
        if (!isFinite(num)) return lo;
        return Math.min(hi, Math.max(lo, num));
      }}

      function monthlyCost(model) {{
        var pTokens = Math.max(0, Number(elPrompt.value) || 0);
        var cTokens = Math.max(0, Number(elCompletion.value) || 0);
        var rpd = Math.max(0, Number(elRpd.value) || 0);
        var hit = clamp(Number(elCache.value) || 0, 0, 1);
        var effectivePromptFactor = 1 - hit * 0.5;
        var reqCost = (pTokens / 1e6) * model.prompt * effectivePromptFactor
          + (cTokens / 1e6) * model.completion;
        return reqCost * rpd * 30;
      }}

      function capsHtml(m) {{
        var out = [];
        if (m.is_free) out.push('<span class="badge badge-free">Free</span>');
        if (m.tools) out.push('<span class="badge badge-cap">Tools</span>');
        if (m.vision) out.push('<span class="badge badge-cap">Vision</span>');
        if (m.reasoning) out.push('<span class="badge badge-reason">Reasoning</span>');
        if (m.structured) out.push('<span class="badge badge-cap">JSON</span>');
        return out.length ? out.join("") : "&mdash;";
      }}

      function render() {{
        var q = (elSearch.value || "").trim().toLowerCase();
        var prov = elProvider.value;
        var minCtx = Math.max(0, Number(elMinCtx.value) || 0);
        var onlyFree = elFree.checked;
        var needTools = elTools.checked;
        var needVision = elVision.checked;
        var needReason = elReasoning.checked;
        var needStruct = elStructured.checked;

        var filtered = [];
        for (var i = 0; i < rawModels.length; i++) {{
          var m = rawModels[i];
          if (prov && m.provider !== prov) continue;
          if (m.context_length < minCtx) continue;
          if (onlyFree && !m.is_free) continue;
          if (needTools && !m.tools) continue;
          if (needVision && !m.vision) continue;
          if (needReason && !m.reasoning) continue;
          if (needStruct && !m.structured) continue;
          if (
            q &&
            m.id.toLowerCase().indexOf(q) === -1 &&
            m.name.toLowerCase().indexOf(q) === -1
          ) continue;
          filtered.push(Object.assign({{}}, m, {{ est_monthly: monthlyCost(m) }}));
        }}

        var key = state.sortKey;
        var mult = state.sortDir === "asc" ? 1 : -1;
        filtered.sort(function (a, b) {{
          var av = a[key];
          var bv = b[key];
          if (typeof av === "string") return av.localeCompare(bv) * mult;
          if (av === bv) return a.id.localeCompare(b.id);
          return (av < bv ? -1 : 1) * mult;
        }});

        elCount.textContent = "Showing " + filtered.length + " of " + rawModels.length + " models";
        elSortInfo.textContent = "Sorted by " + key.replace("_", " ") + " (" + state.sortDir + ")";

        if (!filtered.length) {{
          elRows.innerHTML =
            '<tr><td colspan="8" class="empty-state">' +
            'No models match the active filters.</td></tr>';
          return;
        }}

        var htmlRows = new Array(filtered.length);
        for (var j = 0; j < filtered.length; j++) {{
          var row = filtered[j];
          htmlRows[j] = "<tr>"
            + '<td><span class="model-id">' + escapeHtml(row.id) + "</span>"
            + '<span class="model-name">' + escapeHtml(row.name) + "</span></td>"
            + "<td>" + escapeHtml(row.provider) + "</td>"
            + '<td class="num">' + escapeHtml(fmtCtx(row.context_length)) + "</td>"
            + '<td class="num">' + escapeHtml(fmtPrice(row.prompt)) + "</td>"
            + '<td class="num">' + escapeHtml(fmtPrice(row.completion)) + "</td>"
            + '<td class="num">' + escapeHtml(fmtPrice(row.blended)) + "</td>"
            + '<td class="num">' + escapeHtml(fmtMonthly(row.est_monthly)) + "</td>"
            + "<td>" + capsHtml(row) + "</td>"
            + "</tr>";
        }}
        elRows.innerHTML = htmlRows.join("");
      }}

      var sortableHeaders = document.querySelectorAll("th.sortable");
      for (var k = 0; k < sortableHeaders.length; k++) {{
        sortableHeaders[k].addEventListener("click", function () {{
          var clicked = this.getAttribute("data-sort");
          if (state.sortKey === clicked) {{
            state.sortDir = state.sortDir === "asc" ? "desc" : "asc";
          }} else {{
            state.sortKey = clicked;
            state.sortDir = (clicked === "context_length") ? "desc" : "asc";
          }}
          render();
        }});
      }}

      var inputs = [
        elSearch, elProvider, elMinCtx, elFree, elTools, elVision,
        elReasoning, elStructured, elPrompt, elCompletion, elRpd, elCache
      ];
      for (var idx = 0; idx < inputs.length; idx++) {{
        inputs[idx].addEventListener("input", render);
        inputs[idx].addEventListener("change", render);
      }}

      elReset.addEventListener("click", function () {{
        elSearch.value = "";
        elProvider.value = "";
        elMinCtx.value = "0";
        elFree.checked = false;
        elTools.checked = false;
        elVision.checked = false;
        elReasoning.checked = false;
        elStructured.checked = false;
        render();
      }});

      elTheme.addEventListener("click", function () {{
        var root = document.documentElement;
        var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", next);
        elTheme.textContent = next === "dark" ? "Light mode" : "Dark mode";
      }});

      render();
    }})();
  </script>
</body>
</html>
"""


def write_dashboard(
    models: list[ModelSpec],
    output_path: Path,
    *,
    generated_at: str,
    source: str,
    diff_summary: str | None = None,
) -> Path:
    """Write the self-contained HTML dashboard to disk."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    html_text = render_dashboard_html(
        models,
        generated_at=generated_at,
        source=source,
        diff_summary=diff_summary,
    )
    output_path.write_text(html_text, encoding="utf-8")
    return output_path
