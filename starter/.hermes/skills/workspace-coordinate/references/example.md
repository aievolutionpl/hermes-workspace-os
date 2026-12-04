# Example: fictional garden handoff

Objective: prepare an inventory and a guide from fictional supplied notes. Worker A owns the inventory file; worker B owns the guide file. Only the coordinator writes the shared task board after both handoffs.

Packet to A: input = packet list only; output = inventory file; exclude external contact; check each row against the list; return artifact path, check result, missing quantities and next action. If the list is unavailable, block rather than inventing entries. B receives only the notes needed for the guide.
