import re

def parse_script(script):
    commands = []

    for line in script.splitlines():
        line = line.strip()

        if not line or line.startswith("//"):
            continue

        if line.startswith("activate_trigger("):
            match = re.match(r"activate_trigger\((\d+)\)", line)

            if match:
                trigger_id = int(match.group(1))
                commands.append({
                    "type": "activate_trigger",
                    "id": trigger_id
                })

    return commands


script = """
event start {
    activate_trigger(123)
}
"""

print(parse_script(script))
