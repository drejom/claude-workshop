# Claude Code on HIRN Foundry

How to get access to the Claude models in the HIRN Azure subscription and run your first Claude Code session. Allow about 15 minutes once you have access.

Slides for the talk this accompanies: [slides/hirn.html](https://drejom.github.io/claude-workshop/slides/hirn.html)

## 1. Get access

Access is set up through the group's Azure admin (Julie). We have a Microsoft Foundry resource in the HIRN Azure subscription, and there are two ways to use it:

| Option | What the admin does | What you do |
|---|---|---|
| **Entra ID** (preferred) | Assigns you the `Foundry User` or `Cognitive Services User` role on the resource | Sign in with `az login`; there is no key to store |
| **API key** | Sends you a key for the resource | Set it as `ANTHROPIC_FOUNDRY_API_KEY` |

Also ask for:

- The **resource name**. You need it in step 3.
- The **hosting option** for the Claude deployments. With "Hosted on Azure", prompts and outputs are processed on Azure. With "Hosted on Anthropic infrastructure", they may be processed outside it. Anthropic is the data processor in both cases. See [Microsoft's data privacy page](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/claude-models/data-privacy).

Usage is billed to the HIRN subscription.

## 2. Install Claude Code

macOS, Linux or WSL:

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Windows PowerShell:

```powershell
irm https://claude.ai/install.ps1 | iex
```

Open a new terminal and check it with `claude --version`. For Homebrew, WinGet and npm, see the [Claude Code setup docs](https://code.claude.com/docs/en/setup).

If you are using Entra ID, also install the [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli).

## 3. Point Claude Code at the Foundry resource

Claude Code needs five settings: one to turn Foundry on, one for the resource, and one per model. Each model setting is the **deployment name** in the resource. Check with the admin that the names below match the deployments.

| Setting | Value | What Claude Code uses it for |
|---|---|---|
| `CLAUDE_CODE_USE_FOUNDRY` | `1` | Turns on the Foundry provider |
| `ANTHROPIC_FOUNDRY_RESOURCE` | `your-resource-name` | Provided by the group's Azure admin when your access is set up. Use the name alone, not a URL |
| `ANTHROPIC_DEFAULT_OPUS_MODEL` | `claude-opus-5-5` | Hard problems and planning |
| `ANTHROPIC_DEFAULT_SONNET_MODEL` | `claude-sonnet-5-5` | Everyday work |
| `ANTHROPIC_DEFAULT_HAIKU_MODEL` | `claude-haiku-5-5` | Small background tasks |

In both options below, replace `your-resource-name` with the name provided by the group's Azure admin.

**Option A: settings file.** This works the same on macOS, Linux and Windows. Put this in `~/.claude/settings.json` (on Windows, `%USERPROFILE%\.claude\settings.json`):

```json
{
  "env": {
    "CLAUDE_CODE_USE_FOUNDRY": "1",
    "ANTHROPIC_FOUNDRY_RESOURCE": "your-resource-name",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

**Option B: shell profile.** Add these lines to `~/.zshrc` or `~/.bashrc`, then open a new terminal:

```bash
export CLAUDE_CODE_USE_FOUNDRY=1
export ANTHROPIC_FOUNDRY_RESOURCE='your-resource-name'
export ANTHROPIC_DEFAULT_OPUS_MODEL='claude-opus-5-5'
export ANTHROPIC_DEFAULT_SONNET_MODEL='claude-sonnet-5-5'
export ANTHROPIC_DEFAULT_HAIKU_MODEL='claude-haiku-5-5'
```

## 4. Sign in

**Entra ID:**

```bash
az login
```

Leave `ANTHROPIC_FOUNDRY_API_KEY` unset. Claude Code picks up your `az login` session.

**API key:**

```bash
export ANTHROPIC_FOUNDRY_API_KEY='your-key'
```

In Windows PowerShell:

```powershell
$env:ANTHROPIC_FOUNDRY_API_KEY = 'your-key'
```

Keep the key out of any repository, including a project's `.claude/settings.json`.

## 5. Run your first session

```bash
cd path/to/your/repo
claude
```

Inside Claude Code:

1. Type `/status`. The API provider line should read **Microsoft Foundry** with the resource name.
2. Ask something that changes nothing: `Explain how this repo is laid out. Don't change anything.`
3. Press `Shift+Tab` until you are in plan mode, then describe one small change. Read the plan before you approve it.
4. When it has made the change, review it with `git diff`, not by reading the chat.
5. Run `/init` to have Claude draft a `CLAUDE.md` for the repo. Edit it, then commit it so the whole team shares the same rules.

## Ground rules

- Start each task from a clean `git status`, and commit small steps.
- Give the agent read-only database credentials.
- Use the group's Foundry for work, not a personal account. Our business agreement covers the data we send through it.
- A person reviews every diff before it merges.

## If it doesn't work

| What you see | What to check |
|---|---|
| `Failed to get token from azureADTokenProvider` | Run `az login`, or set `ANTHROPIC_FOUNDRY_API_KEY` |
| Repeated connection errors on the first prompt | `ANTHROPIC_FOUNDRY_RESOURCE` is misspelled or still the placeholder |
| A message that the resource must be a resource name | `ANTHROPIC_FOUNDRY_RESOURCE` is set to a URL; use the name alone |
| `Switched to ... because ... is not available` | A model setting doesn't match a deployment name in the resource; check the names with the group's Azure admin |
| `/status` shows a provider other than Microsoft Foundry | `CLAUDE_CODE_USE_FOUNDRY=1` isn't set in the shell or settings file Claude Code is reading |
| `/logout` is unavailable | Expected on Foundry; sign-in is handled by Azure |

Reference: [Claude Code on Microsoft Foundry](https://code.claude.com/docs/en/microsoft-foundry)
