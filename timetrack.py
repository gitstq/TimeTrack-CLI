#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🕐 TimeTrack-CLI - Lightweight Terminal Time Tracking & Productivity Analysis Engine
轻量级终端时间追踪与生产力分析引擎

A zero-dependency CLI tool for personal and team time management,
task tracking, and productivity analytics.

Author: TimeTrack Team
License: MIT
Version: 1.0.0
"""

import sys
import os
import json
import time
import argparse
import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass, asdict
from enum import Enum

__version__ = "1.0.0"
__author__ = "TimeTrack Team"

# Constants
APP_NAME = "TimeTrack-CLI"
DATA_DIR = Path.home() / ".timetrack"
DATA_FILE = DATA_DIR / "data.json"
CONFIG_FILE = DATA_DIR / "config.json"


class TaskStatus(Enum):
    """Task status enumeration"""
    PENDING = "pending"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"


@dataclass
class Task:
    """Task data model"""
    id: str
    name: str
    description: str
    tags: List[str]
    status: str
    created_at: str
    started_at: Optional[str] = None
    completed_at: Optional[str] = None
    total_seconds: int = 0
    sessions: List[Dict] = None

    def __post_init__(self):
        if self.sessions is None:
            self.sessions = []


@dataclass
class TimeSession:
    """Time session model"""
    start_time: str
    end_time: Optional[str] = None
    duration_seconds: int = 0


class TimeTrackEngine:
    """Core time tracking engine"""

    def __init__(self):
        self.data_dir = DATA_DIR
        self.data_file = DATA_FILE
        self.config_file = CONFIG_FILE
        self.tasks: Dict[str, Task] = {}
        self.current_task_id: Optional[str] = None
        self._ensure_data_dir()
        self._load_data()

    def _ensure_data_dir(self):
        """Ensure data directory exists"""
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def _load_data(self):
        """Load tasks from data file"""
        if self.data_file.exists():
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    for task_id, task_data in data.get('tasks', {}).items():
                        self.tasks[task_id] = Task(**task_data)
                    self.current_task_id = data.get('current_task_id')
            except (json.JSONDecodeError, KeyError) as e:
                print(f"⚠️  Warning: Failed to load data: {e}")
                self.tasks = {}

    def _save_data(self):
        """Save tasks to data file"""
        data = {
            'tasks': {tid: asdict(task) for tid, task in self.tasks.items()},
            'current_task_id': self.current_task_id
        }
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def _generate_id(self) -> str:
        """Generate unique task ID"""
        timestamp = int(time.time() * 1000)
        return f"task_{timestamp}"

    def _get_current_time(self) -> str:
        """Get current time in ISO format"""
        return datetime.datetime.now().isoformat()

    def create_task(self, name: str, description: str = "", tags: List[str] = None) -> Task:
        """Create a new task"""
        if tags is None:
            tags = []
        
        task_id = self._generate_id()
        task = Task(
            id=task_id,
            name=name,
            description=description,
            tags=tags,
            status=TaskStatus.PENDING.value,
            created_at=self._get_current_time()
        )
        self.tasks[task_id] = task
        self._save_data()
        return task

    def start_task(self, task_id: str) -> bool:
        """Start tracking a task"""
        if task_id not in self.tasks:
            print(f"❌ Task not found: {task_id}")
            return False

        # Stop current task if any
        if self.current_task_id and self.current_task_id != task_id:
            self.pause_task(self.current_task_id)

        task = self.tasks[task_id]
        now = self._get_current_time()
        
        if task.status == TaskStatus.PENDING.value:
            task.started_at = now
        
        task.status = TaskStatus.RUNNING.value
        task.sessions.append({
            'start_time': now,
            'end_time': None,
            'duration_seconds': 0
        })
        
        self.current_task_id = task_id
        self._save_data()
        return True

    def pause_task(self, task_id: str) -> bool:
        """Pause a running task"""
        if task_id not in self.tasks:
            return False

        task = self.tasks[task_id]
        if task.status != TaskStatus.RUNNING.value:
            return False

        now = self._get_current_time()
        task.status = TaskStatus.PAUSED.value

        # Update current session
        if task.sessions:
            current_session = task.sessions[-1]
            current_session['end_time'] = now
            start = datetime.datetime.fromisoformat(current_session['start_time'])
            end = datetime.datetime.fromisoformat(now)
            duration = int((end - start).total_seconds())
            current_session['duration_seconds'] = duration
            task.total_seconds += duration

        if self.current_task_id == task_id:
            self.current_task_id = None

        self._save_data()
        return True

    def stop_task(self, task_id: str) -> bool:
        """Stop and complete a task"""
        if task_id not in self.tasks:
            return False

        task = self.tasks[task_id]
        
        if task.status == TaskStatus.RUNNING.value:
            self.pause_task(task_id)

        task.status = TaskStatus.COMPLETED.value
        task.completed_at = self._get_current_time()
        
        if self.current_task_id == task_id:
            self.current_task_id = None

        self._save_data()
        return True

    def delete_task(self, task_id: str) -> bool:
        """Delete a task"""
        if task_id not in self.tasks:
            return False

        if self.current_task_id == task_id:
            self.current_task_id = None

        del self.tasks[task_id]
        self._save_data()
        return True

    def get_task(self, task_id: str) -> Optional[Task]:
        """Get task by ID"""
        return self.tasks.get(task_id)

    def list_tasks(self, status: Optional[str] = None, tag: Optional[str] = None) -> List[Task]:
        """List tasks with optional filtering"""
        tasks = list(self.tasks.values())
        
        if status:
            tasks = [t for t in tasks if t.status == status]
        
        if tag:
            tasks = [t for t in tasks if tag in t.tags]
        
        # Sort by created time, newest first
        tasks.sort(key=lambda x: x.created_at, reverse=True)
        return tasks

    def get_stats(self, days: int = 7) -> Dict:
        """Get productivity statistics"""
        cutoff = datetime.datetime.now() - datetime.timedelta(days=days)
        
        total_time = 0
        completed_count = 0
        tag_time: Dict[str, int] = {}
        daily_time: Dict[str, int] = {}

        for task in self.tasks.values():
            # Count completed tasks
            if task.status == TaskStatus.COMPLETED.value:
                completed_count += 1

            # Calculate time by tag
            for tag in task.tags:
                tag_time[tag] = tag_time.get(tag, 0) + task.total_seconds

            # Calculate time by day
            for session in task.sessions:
                if session['start_time']:
                    start = datetime.datetime.fromisoformat(session['start_time'])
                    if start >= cutoff:
                        day_key = start.strftime('%Y-%m-%d')
                        daily_time[day_key] = daily_time.get(day_key, 0) + session.get('duration_seconds', 0)

            total_time += task.total_seconds

        return {
            'total_tasks': len(self.tasks),
            'completed_tasks': completed_count,
            'total_time_seconds': total_time,
            'total_time_formatted': self._format_duration(total_time),
            'tag_distribution': tag_time,
            'daily_distribution': daily_time
        }

    @staticmethod
    def _format_duration(seconds: int) -> str:
        """Format seconds to human readable string"""
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        
        if hours > 0:
            return f"{hours}h {minutes}m {secs}s"
        elif minutes > 0:
            return f"{minutes}m {secs}s"
        else:
            return f"{secs}s"


class TUI:
    """Terminal User Interface"""

    @staticmethod
    def print_header():
        """Print application header"""
        print("\n" + "=" * 60)
        print("🕐  TimeTrack-CLI - Time Tracking & Productivity Engine")
        print("=" * 60 + "\n")

    @staticmethod
    def print_task(task: Task, engine: TimeTrackEngine):
        """Print task details"""
        status_icons = {
            TaskStatus.PENDING.value: "⏳",
            TaskStatus.RUNNING.value: "▶️ ",
            TaskStatus.PAUSED.value: "⏸️ ",
            TaskStatus.COMPLETED.value: "✅"
        }
        
        icon = status_icons.get(task.status, "❓")
        tags_str = ", ".join(task.tags) if task.tags else "None"
        duration = engine._format_duration(task.total_seconds)
        
        print(f"{icon} [{task.id[:12]}...] {task.name}")
        print(f"   Status: {task.status.upper()}")
        print(f"   Duration: {duration}")
        print(f"   Tags: {tags_str}")
        if task.description:
            print(f"   Description: {task.description}")
        print()

    @staticmethod
    def print_stats(stats: Dict):
        """Print statistics"""
        print("\n" + "-" * 40)
        print("📊 Productivity Statistics")
        print("-" * 40)
        print(f"Total Tasks: {stats['total_tasks']}")
        print(f"Completed: {stats['completed_tasks']}")
        print(f"Total Time: {stats['total_time_formatted']}")
        
        if stats['tag_distribution']:
            print("\n📁 Time by Tags:")
            for tag, seconds in sorted(stats['tag_distribution'].items(), 
                                       key=lambda x: x[1], reverse=True):
                duration = TimeTrackEngine._format_duration(seconds)
                print(f"   • {tag}: {duration}")
        
        if stats['daily_distribution']:
            print("\n📅 Recent Activity:")
            for day in sorted(stats['daily_distribution'].keys(), reverse=True)[:7]:
                seconds = stats['daily_distribution'][day]
                duration = TimeTrackEngine._format_duration(seconds)
                print(f"   • {day}: {duration}")
        print()


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="🕐 TimeTrack-CLI - Time Tracking & Productivity Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s start "Project Alpha" --tags work,urgent
  %(prog)s list
  %(prog)s stop task_123456
  %(prog)s stats --days 30
  %(prog)s export --format html --output report.html
        """
    )
    
    parser.add_argument('--version', action='version', version=f'%(prog)s {__version__}')
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Start command
    start_parser = subparsers.add_parser('start', help='Start a new task or resume existing')
    start_parser.add_argument('name', help='Task name')
    start_parser.add_argument('--desc', '-d', default='', help='Task description')
    start_parser.add_argument('--tags', '-t', default='', help='Comma-separated tags')
    
    # Pause command
    pause_parser = subparsers.add_parser('pause', help='Pause current or specified task')
    pause_parser.add_argument('task_id', nargs='?', help='Task ID (optional)')
    
    # Stop command
    stop_parser = subparsers.add_parser('stop', help='Stop and complete a task')
    stop_parser.add_argument('task_id', help='Task ID')
    
    # List command
    list_parser = subparsers.add_parser('list', help='List all tasks')
    list_parser.add_argument('--status', '-s', choices=['pending', 'running', 'paused', 'completed'],
                            help='Filter by status')
    list_parser.add_argument('--tag', help='Filter by tag')
    
    # Delete command
    delete_parser = subparsers.add_parser('delete', help='Delete a task')
    delete_parser.add_argument('task_id', help='Task ID')
    
    # Status command
    status_parser = subparsers.add_parser('status', help='Show current task status')
    
    # Stats command
    stats_parser = subparsers.add_parser('stats', help='Show productivity statistics')
    stats_parser.add_argument('--days', '-d', type=int, default=7, help='Number of days (default: 7)')
    
    # Export command
    export_parser = subparsers.add_parser('export', help='Export data')
    export_parser.add_argument('--format', choices=['json', 'csv', 'html'], default='json',
                              help='Export format')
    export_parser.add_argument('--output', '-o', required=True, help='Output file path')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(0)
    
    engine = TimeTrackEngine()
    tui = TUI()
    
    if args.command == 'start':
        tags = [t.strip() for t in args.tags.split(',')] if args.tags else []
        task = engine.create_task(args.name, args.desc, tags)
        if engine.start_task(task.id):
            print(f"✅ Task created and started: {task.name}")
            print(f"   ID: {task.id}")
    
    elif args.command == 'pause':
        task_id = args.task_id or engine.current_task_id
        if task_id:
            if engine.pause_task(task_id):
                print(f"⏸️  Task paused: {task_id}")
        else:
            print("❌ No active task to pause")
    
    elif args.command == 'stop':
        if engine.stop_task(args.task_id):
            task = engine.get_task(args.task_id)
            print(f"✅ Task completed: {task.name}")
            print(f"   Total time: {engine._format_duration(task.total_seconds)}")
    
    elif args.command == 'list':
        tasks = engine.list_tasks(args.status, args.tag)
        if tasks:
            tui.print_header()
            for task in tasks:
                tui.print_task(task, engine)
        else:
            print("📭 No tasks found")
    
    elif args.command == 'delete':
        if engine.delete_task(args.task_id):
            print(f"🗑️  Task deleted: {args.task_id}")
    
    elif args.command == 'status':
        if engine.current_task_id:
            task = engine.get_task(engine.current_task_id)
            print(f"▶️  Current task: {task.name}")
            print(f"   Status: {task.status}")
            print(f"   Elapsed: {engine._format_duration(task.total_seconds)}")
        else:
            print("⏹️  No active task")
    
    elif args.command == 'stats':
        stats = engine.get_stats(args.days)
        tui.print_stats(stats)
    
    elif args.command == 'export':
        from exporter import DataExporter
        exporter = DataExporter(engine)
        if exporter.export(args.format, args.output):
            print(f"📤 Exported to: {args.output}")


if __name__ == '__main__':
    main()
