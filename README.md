# voice-tui-kit

Reusable Textual components and base app for building voice AI TUIs.

This package will host:
- Core base application (`BotTUIBase`) with overlays (syslog, RTVI views)
- Services (transport manager wrapper, bot runner, utils)
- Widgets (RTVI list panel, text list panel, input bar, mixins, syslog panel)

Status: skeleton. Code will be migrated from your existing repos.

## Install (uv)

```
uv pip install -e ./voice-tui-kit
```

## Usage

```python
from voice_tui_kit.core.base_app import BotTUIBase
from voice_tui_kit.widgets.rtvi_list_panel import RTVIListPanel
```

You can compose a Textual app by subclassing `BotTUIBase` and arranging
widgets. The base wires a transport manager and runs your bot module.

### Error surfacing for bot import

If your launcher cannot import the bot module, set:

```
TUI_NO_BOT=1
TUI_BOT_IMPORT_ERROR="<your error message>"
```

BotTUIBase will launch the UI and print the error in the syslog panel.

## Roadmap
- Stabilize public API and document contracts
- Add examples: dictation TUI and minimal echo TUI
- Tests for widget copy/scroll and base lifecycle
