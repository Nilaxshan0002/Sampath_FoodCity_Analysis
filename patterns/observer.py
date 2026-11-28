"""
Observer Pattern Implementation
Provides notification system for status updates and event handling
This module implements the Observer pattern for event-driven communication between components
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Callable, Optional
from datetime import datetime


class Observer(ABC):
    """
    Abstract observer interface
    Defines the contract for all observers that listen to subject events
    """
    
    @abstractmethod
    def update(self, subject, event_type: str, data: Any = None):
        """
        Update method called when subject changes
        
        Args:
            subject: The subject that triggered the update
            event_type: Type of event ('start', 'progress', 'complete', 'error', etc.)
            data: Additional data about the event
        """
        pass


class Subject(ABC):
    """
    Abstract subject interface
    Defines the contract for all subjects that can be observed
    """
    
    @abstractmethod
    def attach(self, observer: Observer):
        """Attach an observer to this subject"""
        pass
    
    @abstractmethod
    def detach(self, observer: Observer):
        """Detach an observer from this subject"""
        pass
    
    @abstractmethod
    def notify(self, event_type: str, data: Any = None):
        """Notify all observers of an event"""
        pass


class EventManager(Subject):
    """
    Event manager that handles observer registration and notification
    Implements the Subject interface with a list of observers and event history
    """
    
    def __init__(self):
        self._observers: List[Observer] = []  # List of registered observers
        self._event_history: List[Dict[str, Any]] = []  # History of all events
        self._state: Dict[str, Any] = {}  # Current state of the system
    
    def attach(self, observer: Observer):
        """Attach an observer to receive notifications"""
        if observer not in self._observers:
            self._observers.append(observer)  # Add observer to list
            self._log_event("observer_attached", {"observer": observer.__class__.__name__})
    
    def detach(self, observer: Observer):
        """Detach an observer so it no longer receives notifications"""
        if observer in self._observers:
            self._observers.remove(observer)  # Remove observer from list
            self._log_event("observer_detached", {"observer": observer.__class__.__name__})
    
    def notify(self, event_type: str, data: Any = None):
        """
        Notify all observers of an event
        
        Args:
            event_type: Type of event ('start', 'progress', 'complete', 'error')
            data: Additional event data
        """
        self._log_event(event_type, data)  # Log the event to history
        
        # Loop through all observers and call their update method
        for observer in self._observers:
            try:
                observer.update(self, event_type, data)  # Notify observer
            except Exception as e:
                # Catch and print any errors during notification
                print(f"Error notifying observer {observer.__class__.__name__}: {e}")
    
    def _log_event(self, event_type: str, data: Any):
        """Log event to history with timestamp"""
        self._event_history.append({
            'timestamp': datetime.now(),  # Current timestamp
            'event_type': event_type,      # Type of event
            'data': data                   # Event data
        })
    
    def get_event_history(self) -> List[Dict[str, Any]]:
        """Get the complete event history"""
        return self._event_history
    
    def get_observer_count(self) -> int:
        """Get number of currently attached observers"""
        return len(self._observers)
    
    def clear_history(self):
        """Clear all event history"""
        self._event_history = []


# ============================================
# CONCRETE OBSERVERS
# ============================================

class ConsoleLogger(Observer):
    """Logs events to the console with a prefix"""
    
    def __init__(self, prefix: str = "📝"):
        self.prefix = prefix  # Prefix for console output
    
    def update(self, subject, event_type: str, data: Any = None):
        """Log event to console with timestamp"""
        timestamp = datetime.now().strftime("%H:%M:%S")  # Format timestamp
        # Format data string for output
        if isinstance(data, dict):
            data_str = f" {data}"
        else:
            data_str = f" {data}" if data else ""
        
        print(f"{self.prefix} [{timestamp}] {event_type.upper()}{data_str}")


class FileLogger(Observer):
    """Logs events to a file for persistent storage"""
    
    def __init__(self, log_file: str = "events.log"):
        self.log_file = log_file  # Path to log file
        self._ensure_file_exists()  # Create file if it doesn't exist
    
    def _ensure_file_exists(self):
        """Ensure log file exists by creating it if necessary"""
        import os
        if not os.path.exists(self.log_file):
            with open(self.log_file, 'w') as f:
                f.write("# Event Log\n")
                f.write(f"# Started: {datetime.now()}\n")
    
    def update(self, subject, event_type: str, data: Any = None):
        """Log event to file with timestamp"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Format timestamp
        data_str = f" {data}" if data else ""  # Format data string
        
        with open(self.log_file, 'a') as f:
            f.write(f"[{timestamp}] {event_type.upper()}{data_str}\n")


class EmailNotifier(Observer):
    """Simulates email notifications to a specified email address"""
    
    def __init__(self, email: str):
        self.email = email  # Email address to send notifications to
        self.notifications = []  # List of sent notifications
    
    def update(self, subject, event_type: str, data: Any = None):
        """Send email notification based on event type"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Generate appropriate message based on event type
        if event_type == "complete":
            message = f"✅ Analysis complete! Results ready."
        elif event_type == "error":
            message = f"❌ Error during analysis: {data}"
        elif event_type == "progress":
            message = f"⏳ Progress: {data}"
        else:
            message = f"📢 Event: {event_type}"
        
        # Create notification record
        notification = {
            'timestamp': timestamp,
            'to': self.email,
            'subject': f"Sales Analysis System - {event_type.upper()}",
            'message': message
        }
        
        self.notifications.append(notification)  # Store notification
        print(f"📧 Email sent to {self.email}: {message}")
    
    def get_notifications(self) -> List[Dict[str, Any]]:
        """Get all sent notifications"""
        return self.notifications


class SMSNotifier(Observer):
    """Simulates SMS notifications to a specified phone number"""
    
    def __init__(self, phone: str):
        self.phone = phone  # Phone number to send SMS to
        self.messages = []  # List of sent SMS messages
    
    def update(self, subject, event_type: str, data: Any = None):
        """Send SMS notification based on event type"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Generate appropriate message based on event type
        if event_type == "complete":
            message = "Sales analysis complete!"
        elif event_type == "error":
            message = f"Analysis error: {data[:50] if data else 'Unknown'}"
        else:
            message = f"Status: {event_type}"
        
        # Create SMS record
        sms = {
            'timestamp': timestamp,
            'to': self.phone,
            'message': message
        }
        
        self.messages.append(sms)  # Store SMS
        print(f"📱 SMS sent to {self.phone}: {message}")
    
    def get_messages(self) -> List[Dict[str, Any]]:
        """Get all sent SMS messages"""
        return self.messages


class DashboardUpdater(Observer):
    """Simulates dashboard updates for monitoring systems"""
    
    def __init__(self, dashboard_id: str = "MAIN"):
        self.dashboard_id = dashboard_id  # Dashboard identifier
        self.last_update = None           # Timestamp of last update
        self.status = "idle"              # Current status
        self.progress = 0                 # Progress percentage
    
    def update(self, subject, event_type: str, data: Any = None):
        """Update dashboard based on event type"""
        self.last_update = datetime.now()  # Record update time
        
        # Handle different event types
        if event_type == "start":
            self.status = "running"
            self.progress = 0
            print(f"📊 Dashboard {self.dashboard_id}: Analysis started")
        
        elif event_type == "progress":
            self.progress = data if isinstance(data, (int, float)) else self.progress
            print(f"📊 Dashboard {self.dashboard_id}: Progress {self.progress}%")
        
        elif event_type == "complete":
            self.status = "complete"
            self.progress = 100
            print(f"📊 Dashboard {self.dashboard_id}: Analysis complete! ✅")
        
        elif event_type == "error":
            self.status = "error"
            print(f"📊 Dashboard {self.dashboard_id}: Error: {data}")
        
        else:
            print(f"📊 Dashboard {self.dashboard_id}: Event {event_type}")
    
    def get_status(self) -> Dict[str, Any]:
        """Get current dashboard status"""
        return {
            'dashboard_id': self.dashboard_id,
            'status': self.status,
            'progress': self.progress,
            'last_update': self.last_update
        }


class ProgressTracker(Observer):
    """Tracks progress of long-running operations with step counting"""
    
    def __init__(self):
        self.steps = []           # List of completed steps
        self.current_step = 0     # Current step number
        self.total_steps = 0      # Total number of steps
        self.start_time = None    # Start timestamp
        self.end_time = None      # End timestamp
    
    def update(self, subject, event_type: str, data: Any = None):
        """Track progress based on event type"""
        if event_type == "start":
            self.start_time = datetime.now()  # Record start time
            self.current_step = 0
            self.steps = []
            print(f"⏱️ Progress started")
        
        elif event_type == "progress":
            self.current_step += 1  # Increment step counter
            self.steps.append(data)  # Add step data
            print(f"⏱️ Progress: Step {self.current_step}/{self.total_steps}")
        
        elif event_type == "complete":
            self.end_time = datetime.now()  # Record end time
            duration = (self.end_time - self.start_time).total_seconds()
            print(f"⏱️ Progress complete in {duration:.2f}s")
        
        elif event_type == "error":
            print(f"⏱️ Progress error: {data}")
    
    def set_total_steps(self, total: int):
        """Set the total number of steps for progress tracking"""
        self.total_steps = total
    
    def get_duration(self) -> Optional[float]:
        """Get total duration in seconds"""
        if self.start_time and self.end_time:
            return (self.end_time - self.start_time).total_seconds()
        return None


# ============================================
# ANALYSIS OBSERVER - CUSTOM OBSERVER FOR SALES ANALYSIS
# ============================================

class SalesAnalysisObserver(Observer):
    """
    Specialized observer for sales analysis events
    Tracks analysis-specific events and stores results
    """
    
    def __init__(self, name: str = "SalesAnalyzer"):
        self.name = name  # Name of the analyzer
        self.events = []  # List of recorded events
        self.analysis_results = {}  # Stored analysis results
    
    def update(self, subject, event_type: str, data: Any = None):
        """Handle sales analysis events"""
        # Record event with timestamp
        self.events.append({
            'timestamp': datetime.now(),
            'event_type': event_type,
            'data': data
        })
        
        # Delegate to specific handlers based on event type
        if event_type == "analysis_started":
            self._handle_start(data)
        elif event_type == "analysis_progress":
            self._handle_progress(data)
        elif event_type == "analysis_complete":
            self._handle_complete(data)
        elif event_type == "analysis_error":
            self._handle_error(data)
    
    def _handle_start(self, data):
        """Handle analysis start event"""
        print(f"🔍 {self.name}: Starting analysis...")
        if data:
            print(f"   Parameters: {data}")
    
    def _handle_progress(self, data):
        """Handle analysis progress event"""
        if isinstance(data, dict):
            current = data.get('current', 0)
            total = data.get('total', 100)
            pct = (current / total * 100) if total > 0 else 0
            print(f"   Progress: {current}/{total} ({pct:.1f}%)")
    
    def _handle_complete(self, data):
        """Handle analysis complete event"""
        print(f"✅ {self.name}: Analysis complete!")
        if data:
            self.analysis_results = data  # Store results
            print(f"   Results: {len(data)} items")
    
    def _handle_error(self, data):
        """Handle analysis error event"""
        print(f"❌ {self.name}: Error: {data}")
    
    def get_events(self) -> List[Dict[str, Any]]:
        """Get all recorded events"""
        return self.events
    
    def get_results(self) -> Dict[str, Any]:
        """Get stored analysis results"""
        return self.analysis_results


# ============================================
# USAGE EXAMPLES
# ============================================

def demo_observer_pattern():
    """Demonstrate Observer Pattern usage with practical examples"""
    
    print("=" * 60)
    print("  OBSERVER PATTERN DEMONSTRATION")
    print("=" * 60)
    
    # 1. Create event manager
    manager = EventManager()
    
    # 2. Create observers
    console_logger = ConsoleLogger("📝")
    file_logger = FileLogger("demo_events.log")
    email_notifier = EmailNotifier("admin@sampathfoodcity.com")
    sms_notifier = SMSNotifier("+94-77-123-4567")
    dashboard = DashboardUpdater("MAIN")
    progress = ProgressTracker()
    sales_observer = SalesAnalysisObserver("SalesAnalyzer")
    
    # 3. Attach observers
    print("\n1. Attaching Observers:")
    manager.attach(console_logger)
    manager.attach(file_logger)
    manager.attach(email_notifier)
    manager.attach(sms_notifier)
    manager.attach(dashboard)
    manager.attach(progress)
    manager.attach(sales_observer)
    print(f"   ✓ {manager.get_observer_count()} observers attached")
    
    # 4. Simulate analysis events
    print("\n2. Simulating Analysis Process:")
    
    # Start analysis
    manager.notify("start", {"analysis_type": "bestseller", "data_size": 5000})
    
    # Progress updates
    progress.set_total_steps(5)
    for i in range(1, 6):
        manager.notify("progress", {"current": i, "total": 5, "step": f"Step {i}/5"})
    
    # Analysis progress
    manager.notify("analysis_progress", {"current": 50, "total": 100})
    
    # Complete
    results = {
        'top_product': 'White Bread',
        'total_sales': 12500.00,
        'product_count': 50
    }
    manager.notify("analysis_complete", results)
    
    # 5. Detach an observer
    print("\n3. Detaching SMS Notifier:")
    manager.detach(sms_notifier)
    print(f"   ✓ {manager.get_observer_count()} observers remain")
    
    # 6. Send final event
    manager.notify("complete", "All analyses finished")
    
    # 7. Show event history
    print("\n4. Event History:")
    history = manager.get_event_history()
    print(f"   Total events: {len(history)}")
    for event in history[-5:]:  # Show last 5 events
        print(f"   - {event['event_type']}: {event['data']}")
    
    # 8. Show observer stats
    print("\n5. Observer Statistics:")
    print(f"   Email Notifications: {len(email_notifier.get_notifications())}")
    print(f"   SMS Messages: {len(sms_notifier.get_messages())}")
    print(f"   Dashboard Status: {dashboard.get_status()}")
    print(f"   Sales Events: {len(sales_observer.get_events())}")
    
    print("\n" + "=" * 60)
    print("  Observer Pattern Demo Complete")
    print("=" * 60)


class EventFilter:
    """
    Utility class to filter events by type or data
    Provides static methods for common event filtering operations
    """
    
    @staticmethod
    def filter_by_type(events: List[Dict[str, Any]], event_type: str) -> List[Dict[str, Any]]:
        """Filter events by event type"""
        return [e for e in events if e.get('event_type') == event_type]
    
    @staticmethod
    def filter_by_data(events: List[Dict[str, Any]], key: str, value: Any) -> List[Dict[str, Any]]:
        """Filter events by a specific data field value"""
        return [e for e in events if e.get('data', {}).get(key) == value]
    
    @staticmethod
    def get_timeline(events: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Get timeline information from a list of events"""
        if not events:
            return {}
        
        return {
            'first_event': events[0]['timestamp'],  # Timestamp of first event
            'last_event': events[-1]['timestamp'],   # Timestamp of last event
            'event_count': len(events),              # Total event count
            'duration': (events[-1]['timestamp'] - events[0]['timestamp']).total_seconds()  # Total duration
        }


if __name__ == "__main__":
    # Run demo when script is executed directly
    demo_observer_pattern()