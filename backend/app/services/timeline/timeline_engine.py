from typing import Dict, List
from datetime import datetime
from groq import AsyncGroq
from app.core.config import settings


class TimelineReconstructionEngine:
    def __init__(self):
        self.client = AsyncGroq(api_key=settings.GROQ_API_KEY) if settings.GROQ_API_KEY else None

    async def reconstruct_timeline(self, dynamic_analysis: Dict) -> Dict:
        """
        Reconstruct fraud timeline from dynamic analysis events.
        """
        try:
            behavior_events = dynamic_analysis.get("behavior_events", [])
            
            if not behavior_events:
                return {
                    "events": [],
                    "narrative": "No behavior events detected"
                }
            
            # Sort events by timestamp
            sorted_events = sorted(behavior_events, key=lambda x: x.get("timestamp", ""))
            
            # Build timeline events
            timeline_events = []
            for event in sorted_events:
                timeline_event = {
                    "timestamp": event.get("timestamp"),
                    "event_type": event.get("event_type"),
                    "description": event.get("description"),
                    "details": event.get("details", {})
                }
                timeline_events.append(timeline_event)
            
            # Generate narrative
            narrative = await self._generate_narrative(timeline_events)
            
            return {
                "events": timeline_events,
                "narrative": narrative
            }
            
        except Exception as e:
            print(f"Timeline reconstruction error: {e}")
            return {
                "events": [],
                "narrative": "Timeline reconstruction failed"
            }

    async def _generate_narrative(self, events: List[Dict]) -> str:
        """
        Generate human-readable narrative from timeline events.
        """
        try:
            if self.client:
                return await self._ai_generate_narrative(events)
            else:
                return self._rule_based_narrative(events)
        except Exception as e:
            print(f"Narrative generation error: {e}")
            return self._rule_based_narrative(events)

    async def _ai_generate_narrative(self, events: List[Dict]) -> str:
        """
        Use AI to generate narrative.
        """
        events_str = "\n".join([
            f"{e['timestamp']}: {e['event_type']} - {e['description']}"
            for e in events
        ])
        
        prompt = f"""
Convert the following timeline of Android application behavior into a clear, human-readable narrative that explains what the application is doing and the potential fraud implications.

Timeline:
{events_str}

Provide a concise narrative that explains:
1. What the application did
2. The sequence of events
3. Potential fraud implications
"""
        
        response = await self.client.chat.completions.create(
            model="llama3-70b-8192",
            messages=[
                {"role": "system", "content": "You are a malware analysis expert specializing in fraud behavior reconstruction."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )
        
        return response.choices[0].message.content

    def _rule_based_narrative(self, events: List[Dict]) -> str:
        """
        Rule-based narrative generation as fallback.
        """
        if not events:
            return "No behavior events detected."
        
        narrative_parts = []
        
        # Start with installation
        if events[0].get("event_type") == "install":
            narrative_parts.append(f"The application was installed at {events[0]['timestamp']}.")
        
        # Check for permission requests
        permission_events = [e for e in events if "permission" in e.get("event_type", "").lower()]
        if permission_events:
            narrative_parts.append(f"It requested {len(permission_events)} permissions during execution.")
        
        # Check for accessibility
        accessibility_events = [e for e in events if "accessibility" in e.get("event_type", "").lower()]
        if accessibility_events:
            narrative_parts.append("The application enabled accessibility services, which can be used to monitor user interactions.")
        
        # Check for SMS access
        sms_events = [e for e in events if "sms" in e.get("event_type", "").lower()]
        if sms_events:
            narrative_parts.append("The application accessed SMS messages, potentially to intercept OTP codes.")
        
        # Check for network activity
        network_events = [e for e in events if "network" in e.get("event_type", "").lower()]
        if network_events:
            narrative_parts.append(f"The application established {len(network_events)} network connections.")
        
        # Check for overlay
        overlay_events = [e for e in events if "overlay" in e.get("event_type", "").lower()]
        if overlay_events:
            narrative_parts.append("The application created overlay windows, which can be used for phishing attacks.")
        
        # Check for screen capture
        screen_events = [e for e in events if "screen" in e.get("event_type", "").lower()]
        if screen_events:
            narrative_parts.append("The application attempted to capture screen content.")
        
        if not narrative_parts:
            narrative_parts.append("The application executed with minimal suspicious activity detected.")
        
        return " ".join(narrative_parts)


timeline_engine = TimelineReconstructionEngine()
