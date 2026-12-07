# Agents
## Tracker of this repository
The issues of this repository live on Jira, on the site https://sakamura.atlassian.net/, in the project Pianola, with key `PIA`: an issue such as `PIA-10` is a Jira issue of that project. A Confluence space with the same name lives on the same site.

When the user asks to work on an issue of this repository, do not use the `pianola` plugin: this repository is Pianola itself, and the plugin is what it builds. Read the issue from Jira and work on it in this session. When the work on the issue starts, move it to the status In Progress.

## Checks before a release
The folder `checks/` holds the checks that make sure the files of the plugin are consistent with each other before it is released: the schema, the defaults, the example and the manifest. They are not part of the plugin, so they stay outside `plugin/`. The tests of the behaviour of the plugin's code are in `tests/` (see "Tests"). Each `.py` file of the folder is a check that passes when it exits with 0, and `checks/run-all.py` runs them all:

```
uv run checks/run-all.py
```

Run it before releasing a version of the plugin, and after every change to `plugin/protocol/config.schema.json`. A change to the schema updates `plugin/examples/config.yaml` too, because `checks/config-example.py` fails when the example misses a key of the schema.

## Tests
The folder `tests/` holds the automated tests of the behaviour of the plugin's code, such as the scripts in `plugin/scripts/`. They are written with `pytest` and run with:

```
uv run --with pytest pytest tests
```

Run them after every change to the code they test, and before releasing a version of the plugin. A new script of the plugin comes with its tests in this folder.

## Changing the factory
Before changing any file of this repository that is not documentation (see `docs/decisions/README.md` for which files are documentation), read `docs/decisions/rationale.md` and load the `factory-architect` skill. The change may touch a recorded decision.
