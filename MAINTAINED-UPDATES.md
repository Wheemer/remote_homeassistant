# Main maintenance branch

`codex/maintained-main` retains the installed 4.6.1 runtime, including owned-state removal, action-target discovery, opt-in device/category mirroring and full-name preservation. Private instance options and credentials are not part of this repository.

Main's Marketplace source must be Wheemer/remote_homeassistant and explicitly follow this branch. It is protected against force pushes and deletion, and requires the metadata-compatibility check, including for administrators. Stage upstream updates on another branch and submit a PR into this maintained branch. Do not reset it to stock upstream or switch Main's Marketplace source back to stock until the upstream metadata PR is merged and its release verified.

The check runs the full integration suite, native Home Assistant registry identity/group/category tests and a guard for the installed entry points. Intentional upstream refactors must update the guard and retain behavior tests. The twelve existing expected failures in the 4.6.1 test suite remain separate known upstream defects; they are not claimed fixed here.
