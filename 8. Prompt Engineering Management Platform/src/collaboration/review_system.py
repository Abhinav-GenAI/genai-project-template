class ReviewSystem:
    def submit_review(self, prompt_id, reviewer_id, approved=True):
        return {"status": "approved" if approved else "rejected"}
