import importlib

class Rule:
    def apply(self, agent):
        """Override this method to apply a custom rule."""
        raise NotImplementedError

class LoyaltyBonusRule(Rule):
    def apply(self, agent):
        if agent.get("seniorityMonths", 0) >= 24:
            return 200
        return 0

class HighPerformerRule(Rule):
    def apply(self, agent):
        if agent.get("performanceScore", 0) >= 90:
            return 300
        return 0

# Registry for rule names to classes
ALL_RULES = {
    "LoyaltyBonusRule": LoyaltyBonusRule,
    "HighPerformerRule": HighPerformerRule
}

def load_rules_from_config(rule_names):
    return [ALL_RULES[name]() for name in rule_names if name in ALL_RULES]