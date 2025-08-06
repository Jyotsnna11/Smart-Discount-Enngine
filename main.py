import json
import sys
from allocator import allocate_discounts

def main(input_file='input.json'):
    with open('config.json', 'r') as cfg:
        config = json.load(cfg)

    with open(input_file, 'r') as inp:
        data = json.load(inp)

    allocations = allocate_discounts(
        data['siteKitty'],
        data['salesAgents'],
        config['weights'],
        config.get('min_alloc', 500)
    )

    results = []
    total_allocated = sum(allocations)
    remaining_kitty = data['siteKitty'] - total_allocated

    for agent, alloc in zip(data['salesAgents'], allocations):
        justification = "High performer" if agent['performanceScore'] >= 80 else "Moderate performer"
        results.append({
            "id": agent['id'],
            "assignedDiscount": int(alloc),
            "justification": justification
        })

    summary = {
        "totalAllocated": total_allocated,
        "remainingKitty": remaining_kitty,
        "agentCount": len(data['salesAgents'])
    }

    with open('output.json', 'w') as out:
        json.dump({"allocations": results, "summary": summary}, out, indent=2)

if __name__ == "__main__":
    input_file = sys.argv[1] if len(sys.argv) > 1 else 'input.json'
    main(input_file)