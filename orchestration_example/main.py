"""Minimal multi-provider LLM orchestration with failover and retries.

Demonstrates production reliability patterns for founding-engineer work.
"""

import time
import random
from typing import Optional

class Provider:
    def __init__(self, name: str, fail_rate: float = 0.3):
        self.name = name
        self.fail_rate = fail_rate

    def call(self, prompt: str) -> str:
        if random.random() < self.fail_rate:
            raise Exception(f"{self.name} unavailable")
        return f"[{self.name}] Response to: {prompt}"

def call_with_failover(prompt: str, providers: list[Provider], max_retries: int = 3) -> str:
    """Try providers in order with exponential backoff on failure."""
    for provider in providers:
        for attempt in range(max_retries):
            try:
                return provider.call(prompt)
            except Exception as e:
                wait = 2 ** attempt
                print(f"{provider.name} attempt {attempt+1} failed: {e}. Retrying in {wait}s...")
                time.sleep(wait)
    raise Exception("All providers failed")

if __name__ == "__main__":
    providers = [
        Provider("Primary", fail_rate=0.6),
        Provider("Secondary", fail_rate=0.2),
        Provider("Tertiary", fail_rate=0.1),
    ]
    result = call_with_failover("Summarize the key risks in this credit agreement", providers)
    print("Final result:", result)
