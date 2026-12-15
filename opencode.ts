// OpenCode plugin: registers every skills/<name>/SKILL.md of this package (TICKET011).
import { readdirSync, readFileSync, existsSync } from "node:fs"
import { join } from "node:path"
import { fileURLToPath } from "node:url"

const root = fileURLToPath(new URL("./skills", import.meta.url))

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

export default {
  id: "floatman",
  // OpenCode 2.x
  async setup(ctx: any) {
    await ctx.skill.transform((editor: any) => {
      for (const skill of skills()) if (!editor.get(skill.id)) editor.add(skill)
    })
  },
  // OpenCode 1.x: add the folder to the configured skill paths
  async server() {
    return {
      config: async (config: { skills?: string[] | { paths?: string[] } }) => {
        if (Array.isArray(config.skills)) config.skills.push(root)
        else (config.skills ??= {}).paths = [...(config.skills.paths ?? []), root]
      },
    }
  },
}
