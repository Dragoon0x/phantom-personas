"""
Phantom Persona Engine
Simulates synthetic user behavior over time with persistent memory and emotional states.
"""

import json
import sys
import random
from pathlib import Path
from datetime import datetime, timedelta

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False


class PhantomPersona:
    """A synthetic user with memory, emotions, and behavioral patterns."""

    def __init__(self, config_path: str):
        content = Path(config_path).read_text()
        if config_path.endswith(('.yaml', '.yml')):
            if not HAS_YAML: raise ImportError("pip install pyyaml")
            self.config = yaml.safe_load(content)
        else:
            self.config = json.loads(content)

        self.state = dict(self.config["emotional_state"])
        self.memories = []
        self.day = 0
        self.timeline = []

    def simulate_day(self, event: dict = None):
        """Simulate one day of the persona's relationship with the brand."""
        self.day += 1
        entry = {"day": self.day, "state_before": dict(self.state), "event": None, "actions": []}

        # Natural decay
        self.state["engagement"] = max(0, self.state["engagement"] - 0.005)
        self.state["boredom"] = min(1, self.state["boredom"] + 0.008)

        # Process event if any
        if event:
            entry["event"] = event
            self._process_event(event)

        # Check triggers
        actions = self._check_triggers()
        entry["actions"] = actions
        entry["state_after"] = dict(self.state)

        self.timeline.append(entry)
        return entry

    def _process_event(self, event: dict):
        """Process a brand event and update emotional state."""
        valence = event.get("valence", "neutral")
        intensity = event.get("intensity", 0.5)
        mem_weight = self.config["memory"]

        if valence == "positive":
            weight = mem_weight["positive_memory_weight"]
            self.state["trust"] = min(1, self.state["trust"] + 0.1 * intensity * weight)
            self.state["satisfaction"] = min(1, self.state["satisfaction"] + 0.15 * intensity * weight)
            self.state["frustration"] = max(0, self.state["frustration"] - 0.1 * intensity)
            self.state["boredom"] = max(0, self.state["boredom"] - 0.1)
            self.state["engagement"] = min(1, self.state["engagement"] + 0.1)

        elif valence == "negative":
            weight = mem_weight["negative_memory_weight"]
            self.state["trust"] = max(0, self.state["trust"] - 0.1 * intensity * weight)
            self.state["satisfaction"] = max(0, self.state["satisfaction"] - 0.15 * intensity * weight)
            self.state["frustration"] = min(1, self.state["frustration"] + 0.2 * intensity * weight)

        self.memories.append({"day": self.day, "event": event, "state": dict(self.state)})
        if len(self.memories) > self.config["memory"]["capacity"]:
            self.memories.pop(0)

    def _check_triggers(self) -> list:
        """Check if any behavioral triggers are met."""
        actions = []
        triggers = self.config["behavior_triggers"]

        # Churn check
        churn = triggers.get("churn_threshold", {})
        if self.state["trust"] <= churn.get("trust", 0) and self.state["satisfaction"] <= churn.get("satisfaction", 0):
            actions.append({"action": "CHURN", "reason": "Trust and satisfaction below threshold"})

        # Complaint check
        complaint = triggers.get("complaint_threshold", {})
        if self.state["frustration"] >= complaint.get("frustration", 1):
            actions.append({"action": "COMPLAINT", "frustration": self.state["frustration"]})

        # Advocacy check
        advocacy = triggers.get("advocacy_threshold", {})
        if self.state["trust"] >= advocacy.get("trust", 1) and self.state["satisfaction"] >= advocacy.get("satisfaction", 1):
            actions.append({"action": "ADVOCATE", "trust": self.state["trust"]})

        # Boredom check
        boredom = triggers.get("boredom_threshold", {})
        if self.state["boredom"] >= boredom.get("boredom", 1):
            actions.append({"action": "DISENGAGE", "boredom": self.state["boredom"]})

        return actions

    def get_summary(self) -> dict:
        return {
            "persona": self.config["persona_id"],
            "archetype": self.config["archetype"],
            "days_simulated": self.day,
            "final_state": self.state,
            "total_events": len(self.memories),
            "churned": any(e.get("actions") and any(a["action"] == "CHURN" for a in e["actions"]) for e in self.timeline),
            "complaints": sum(1 for e in self.timeline for a in e.get("actions", []) if a["action"] == "COMPLAINT"),
            "advocacy_moments": sum(1 for e in self.timeline for a in e.get("actions", []) if a["action"] == "ADVOCATE"),
        }


# Example events
SAMPLE_EVENTS = [
    {"type": "good_support", "valence": "positive", "intensity": 0.7, "description": "Quick helpful support response"},
    {"type": "shipping_delay", "valence": "negative", "intensity": 0.6, "description": "Order delayed 3 days"},
    {"type": "feature_launch", "valence": "positive", "intensity": 0.4, "description": "New feature announcement"},
    {"type": "price_increase", "valence": "negative", "intensity": 0.8, "description": "10% price increase"},
    {"type": "bug_encountered", "valence": "negative", "intensity": 0.5, "description": "App crash during checkout"},
    {"type": "personal_email", "valence": "positive", "intensity": 0.6, "description": "Personalized thank you email"},
    None, None, None,  # No-event days
]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python persona-engine.py <archetype.yaml> [--simulate N]")
        sys.exit(1)

    days = 30
    if "--simulate" in sys.argv:
        idx = sys.argv.index("--simulate")
        days = int(sys.argv[idx + 1])

    persona = PhantomPersona(sys.argv[1])

    print(f"Simulating {persona.config['archetype']} for {days} days...\n")

    for day in range(days):
        event = random.choice(SAMPLE_EVENTS)
        result = persona.simulate_day(event)

        if result["actions"]:
            for action in result["actions"]:
                print(f"  Day {result['day']}: {action['action']} - {action.get('reason', '')}")

    summary = persona.get_summary()
    print(f"\n{'='*50}")
    print(f"Simulation Complete: {summary['archetype']}")
    print(f"Days: {summary['days_simulated']}")
    print(f"Churned: {summary['churned']}")
    print(f"Complaints: {summary['complaints']}")
    print(f"Advocacy moments: {summary['advocacy_moments']}")
    print(f"Final state: {json.dumps(summary['final_state'], indent=2)}")

    # Save output
    output = Path("output")
    output.mkdir(exist_ok=True)
    (output / "simulation-latest.json").write_text(json.dumps({
        "summary": summary,
        "timeline": persona.timeline,
    }, indent=2))
    print(f"\nFull timeline saved to output/simulation-latest.json")
