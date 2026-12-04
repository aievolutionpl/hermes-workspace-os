# Example: fictional review

Scope: a fictional change that stops a garden inventory from displaying missing quantities. Evidence: the changed rendering branch omits the unknown marker. Finding: a reader may interpret a blank as zero; cite the actual file and line when reviewing a real diff. Suggested check: a non-mutating review of the test that covers missing values. No push or vulnerability reproduction is part of review.
