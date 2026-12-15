// OpenCode plugin: registers every skills/<name>/SKILL.md of this package (TICKET011), and is the
// OpenCode hook adapter for the terminal notice (TICKET013, ADR003).
import { readdirSync, readFileSync, existsSync } from "node:fs"
import { join } from "node:path"
import { fileURLToPath } from "node:url"
import { spawn } from "node:child_process"

const root = fileURLToPath(new URL("./skills", import.meta.url))
const hookCore = fileURLToPath(new URL("./hooks/terminal_notice.py", import.meta.url))

function skills() {
  return readdirSync(root)
    .map((dir) => join(root, dir, "SKILL.md"))
    .filter((path) => existsSync(path))
    .map((path) => {
      const content = readFileSync(path, "utf8")
      const field = (key: string) => content.match(new RegExp(`^${key}:\\s*(.*)$`, "m"))?.[1].trim() ?? ""
      return { id: field("name"), name: field("name"), description: field("description"), path, content }
    })
}

// permission.asked (1.x newer and 2.x); permission.updated (older 1.x)
const isPermissionAsk = (type?: string) => type === "permission.asked" || type === "permission.updated"

// One notice per request, even when both the 1.x and 2.x paths run or an event repeats.
const noticed = new Set<string>()

// Hand the folder and a message to the hook core; never wait on it, never throw.
// Names the permission only, never its patterns: they can hold the command and its secrets.
function terminalNotice(directory: string, p: any) {
  try {
    const id = String(p?.id ?? "")
    if (id && noticed.has(id)) return
    if (id) noticed.add(id)
    const what = String(p?.permission ?? p?.action ?? p?.type ?? "a tool")
    spawn("python3", [hookCore, "--agent", "opencode", "--cwd", directory, "--message",
      `OpenCode needs your permission: ${what}`], { stdio: "ignore", detached: true })
      .on("error", () => {})
      .unref()
  } catch {}
}

export default {
  id: "floatman",
  // OpenCode 2.x
  async setup(ctx: any) {
    await ctx.skill.transform((editor: any) => {
      for (const skill of skills()) if (!editor.get(skill.id)) editor.add(skill)
    })
    const directory = ctx.location?.directory ?? process.cwd()
    void (async () => {
      try {
        for await (const e of ctx.event.subscribe()) if (isPermissionAsk(e?.type)) terminalNotice(directory, e.properties ?? e)
      } catch {}
    })()
  },
  // OpenCode 1.x: add the folder to the configured skill paths; post the notice on permission events
  async server(input: { directory?: string } = {}) {
    return {
      config: async (config: { skills?: string[] | { paths?: string[] } }) => {
        if (Array.isArray(config.skills)) config.skills.push(root)
        else (config.skills ??= {}).paths = [...(config.skills.paths ?? []), root]
      },
      event: async ({ event }: { event: any }) => {
        if (isPermissionAsk(event?.type)) terminalNotice(input.directory ?? process.cwd(), event.properties)
      },
    }
  },
}
