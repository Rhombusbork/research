# Connections (MCP, plugins)

Config: [.mcp.json](.mcp.json) (MCP), [.claude/settings.json](.claude/settings.json) (plugins). Active only in the research folder.
Approve in `/mcp` on first use. Ones needing an account open a login window on the first call.

## MCP servers
| Name | Use | Account | Operator |
|---|---|---|---|
| pubmed | medical/life-science literature search | not needed | Anthropic |
| chembl | compounds, targets, bioactivity | not needed | Anthropic |
| clinical-trials | ClinicalTrials.gov trials | not needed | Anthropic |
| biorxiv | bioRxiv/medRxiv preprints | not needed | Anthropic |
| opentargets | target–disease association evidence | not needed | Open Targets |
| consensus | evidence-synthesis literature search | free account | Consensus |
| wiley-scholar | Wiley journal full text | free account | Wiley Scholar Gateway |
| synapse | Sage research data repository | free account | Sage Bionetworks |
| biorender | scientific illustration | free account | BioRender |
| owkin | pathology/clinical AI data | account | Owkin |
| playwright | headless browser (existing) | not needed | local |

URL source: anthropics/knowledge-work-plugins `bio-research/.mcp.json` (checked 2026-12-11).

## Plugins
| Name | Kind | Use |
|---|---|---|
| scientific-problem-selection@life-sciences | skill | choosing research topics |

## Not added
- Benchling: enterprise, server URL not public.
- scRNA, nextflow, allotrope skills: unrelated to current topics; also removed from the marketplace.
- UniProt, Ensembl, gnomAD: no official MCP → public REST APIs from scripts (docs/analysis.md).

## Management
- Add: `claude mcp add --transport http --scope project <이름> <URL>`, then a row in this table.
- Remove: `claude mcp remove <이름> --scope project`.
- Status: `claude mcp list`.

## Subagents (blocked by user instruction, 2026-12-13)
- The Agent/Task tool is blocked **in every folder** by `~/.claude/hooks/block-agents.py` (PreToolUse hook registered in `~/.claude/settings.json`). Purpose: save usage.
- The only exception is `web-fetch`: this environment has no WebFetch tool, so blocking it would make papers and web pages unreadable.
- Block completely: set `ALLOW` in that file to `set()`. Unblock: remove the hook registration from `~/.claude/settings.json`.
- Backup to restore: `~/.claude/settings.json.bak-agents`.

## Calling tools conservatively (2026-12-13)
- MCP tools load **by name only**; schemas are fetched right before a call (ToolSearch). So many servers cost little per call, but each server's
  **instructions text enters every session whole**.
- Unused servers are turned off with `disabledMcpjsonServers` in `~/.claude/settings.json`.
  Off: `biorender` (image generation, unused), `synapse` (unused), `owkin` (auth fails → can't call).
  `.mcp.json` stays as is — the list remains as a record; deleting one name line re-enables it.
- **2026-12-13 at the user's request the other 8 are off by default too**: `pubmed`, `consensus`, `biorxiv`, `chembl`, `clinical-trials`, `opentargets`, `wiley-scholar`, `playwright`.
  This keeps their instructions out of every session. When needed, enable only that server via `/mcp` in chat.
  Likely to enable: `playwright` (web-UI-only sources such as FDA Safety Labeling Changes), `consensus`/`wiley-scholar` (full text).
  Default literature search: `WebSearch` and PubMed E-utilities REST scripts.
  Undo: remove the name from `disabledMcpjsonServers` in `~/.claude/settings.json`.
- Can't turn off: skill bundles synced to the account (`zizi-skills` 45 etc.) can't be disabled locally;
  remove them in the claude.ai plugin settings. They take roughly 10k tokens per session [추론: SKILL.md description 길이 합산].
