"""
ALL-is-One macOS Platform Adapter
"""

from Platform.adapter import PlatformAdapter
from Platform.macOS.discovery import MacOSDiscovery
from Platform.macOS.monitor import MacOSMonitor


class MacOSAdapter(PlatformAdapter):
    """
    macOS implementáció.
    """

    def __init__(self):
        self.discovery = MacOSDiscovery()
        self.monitor = MacOSMonitor()

    def discover(self):
        return self.discovery.run()

    def start_monitor(self):
        self.monitor.start()

    def stop_monitor(self):
        self.monitor.stop()

    def is_supported(self):
        return True