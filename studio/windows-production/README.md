# Historically Feral: Windows production toolkit

**Deployment status:** starter configuration and manual gate only; not installed or verified on the owner's PC. The existing renderer, approved voice files, story assets, posting tracker and social queues are untouched. GitHub is public: never commit review recordings, identities, contacts, signing documents, credentials, local model outputs or private previews.

## Set up on a personal Windows 10/11 PC

1. Check Windows version, available disk, GPU and RAM. Open Task Manager > Performance > GPU and Memory. A discrete GPU and 32 GB RAM are useful for running multiple tools, but the exact models depend on the hardware. Do not run a heavy generation model while rendering if memory is tight.
2. Install Git, WSL2 and [Docker Desktop](https://docs.docker.com/desktop/setup/install/windows-install/); enable WSL2 integration. Docker Desktop is free for qualifying personal/small-business use; confirm terms. Keep local services bound to loopback. Do not forward ports or enable remote access. If using this kit without Git, download only the files in this directory from GitHub (the main media repository is very large).
3. In PowerShell, change to this folder and run:
   ```powershell
   docker compose config
   docker compose up -d
   docker compose ps
   ```
   Open http://localhost:5678 (n8n) and http://localhost:3001 (DocuSeal). Set up local owner accounts. No cloud plans, payment information or external AI keys are required for these starter services. The defaults use moving image tags; pin tested tags before regular use.
4. In n8n import `editorial-gate.json` from file, keep it inactive and run manually. It begins with a deliberately blocked sample and outputs a checklist for all nine tools. Enter only real completed approvals, never mark hypothetical evidence true. It has no posting nodes and always returns posting_authorized=false. It does not query social platforms or verify historical truth.
5. Follow the remaining official installations below. Plane and Twenty each need their own stack and database. Configure their documented port mapping on loopback, use different host ports (suggested 8080 and 3002), and confirm Docker port bindings before starting. Keep their secrets and data outside the public repo. Do not run all services until the PC's resources are known.

| App | Windows setup / source | Historically Feral role | Acceptance check |
|---|---|---|---|
| ComfyUI | [Comfy Desktop](https://docs.comfy.org/installation/desktop/overview) | Historical environment/prop cutaway candidates only. Never replace approved hosts, studio or comic art. | Save one private 16:9 candidate; compare to approved art and check historical accuracy and model license. |
| Chatterbox | [Upstream source](https://github.com/resemble-ai/chatterbox) in a separate WSL2 Python environment, following its published requirements | Scratch pronunciation/pacing experiments with a generic voice; archived, unsupported research. Do not upload or clone the approved hosts; never route into production. | One private generic-voice scratch line, clearly labeled non-production. Skip if unsupported on this hardware. |
| Handy | [Windows releases](https://github.com/cjpais/Handy/releases) | Dictate new story ideas and script notes locally. | Transcribe a short note without cloud services and review it. |
| Cap | [Desktop releases](https://github.com/CapSoftware/Cap/releases) | Record private QA walkthroughs, using local file export. | Screen-record a preview critique; no public share link. |
| Plane | [Official repo and self-host link](https://github.com/makeplane/plane) / [Docker self-host method](https://developers.plane.so/self-hosting/methods/docker-compose) | Project stages: Research, Script, Render, QA, Owner Review, Ready. | Create project HF Studio; add a local test issue and move it through stages. Stay on a free/community plan. |
| Meetily | [Windows releases](https://github.com/Zackriya-Solutions/meetily/releases) | Transcribe consented editorial sessions, optionally summarize using local models. | Capture a consented sample and locally review transcript; no confidential employer material. |
| DocuSeal | Included in compose; [official docs](https://www.docuseal.com/install) | Private consent, rights/license notes, contributor releases and approval signoffs. | Sign a dummy internal form; no external email or real agreement without the owner's instruction. |
| Twenty | [Docker Compose](https://docs.twenty.com/developers/self-host/capabilities/docker-compose) | Private sponsor/contact/partnership pipeline, with consent and no automatic outreach. | Create a dummy local lead, no external sends. |
| n8n | Included in compose; [official docs](https://docs.n8n.io/hosting/) | Manual editorial readiness check, later optional connections after testing. | Run the blocked demo, then test a complete dummy review; confirm both prohibit publishing. |

Use free local models and check their terms for monetized content; no paid services or subscriptions without the owner's explicit approval. Chatterbox is retired and may fail to install; it is an optional sandbox, not a production dependency. Native applications are installed separately. A Windows PC must be running while local services are in use.

## Production handoffs

- **Plane:** episode work item includes stable story ID, format, claim review, duplicate review, script path, render QA, approved cast check and private preview approval. CLAUDE owns Shorts (original Kokoro shorts narration, original comic art). ChatGPT owns long-form (approved her/him references, Pocket TTS, fixed two-host studio).
- **Handy / Meetily:** turn reviewed dictated notes and consented meeting transcripts into research/script inputs. Keep raw audio and transcription out of the public repository.
- **ComfyUI:** use original licensed models and user-approved style references for *candidate* cutaways. No generated imagery can be presented as authentic archive evidence.
- **Chatterbox:** isolated generic audio testing only. Never change any of the production voice IDs, reference files or theme. All long videos need a playable owner preview before release.
- **Cap:** record QA demonstration; use existing `studio/hf_studio.py research`, `qa`, and approved cast check. Keep preview private.
- **DocuSeal:** record only authorized rights/signoff decisions locally; no automatic signing.
- **Twenty:** manage opted-in contacts and sponsors. No external outreach without explicit approval; don't put personal data on GitHub.
- **n8n:** gate checks input flags and creates a task summary; never changes posting/tracker files, uploads, deletes, schedules, emails or publishes anything. Actual production action must be separately approved.

## Stop/backup

`docker compose stop` stops the two starter services without deleting data. Back up the two named Docker volumes with services stopped before upgrades; keep backups private. Never use `docker compose down -v` unless the owner specifically wants to permanently delete data. Plane/Twenty follow their own upstream backup instructions.

## Verification

The gate's JavaScript was exercised against seven checks: complete review, missing approval, string instead of true, mismatched ID, no posting authorization, empty record, nine role entries. These are logic tests, not an actual running n8n or Windows deployment. Existing Studio unit suite and end-to-end render still need to be run from a full local checkout with the required dependencies. No claim is made that the nine apps are installed or connected.
