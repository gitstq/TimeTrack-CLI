#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
📤 Data Exporter Module for TimeTrack-CLI
Supports JSON, CSV, and HTML report formats
"""

import json
import csv
from datetime import datetime
from pathlib import Path
from typing import Optional


class DataExporter:
    """Export time tracking data in various formats"""

    def __init__(self, engine):
        self.engine = engine

    def export(self, format_type: str, output_path: str) -> bool:
        """Export data in specified format"""
        if format_type == 'json':
            return self._export_json(output_path)
        elif format_type == 'csv':
            return self._export_csv(output_path)
        elif format_type == 'html':
            return self._export_html(output_path)
        return False

    def _export_json(self, output_path: str) -> bool:
        """Export to JSON format"""
        data = {
            'export_time': datetime.now().isoformat(),
            'tasks': [self._task_to_dict(task) for task in self.engine.tasks.values()],
            'stats': self.engine.get_stats(days=30)
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True

    def _export_csv(self, output_path: str) -> bool:
        """Export to CSV format"""
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Name', 'Description', 'Tags', 'Status', 
                           'Created At', 'Started At', 'Completed At', 'Total Time (s)'])
            
            for task in self.engine.tasks.values():
                writer.writerow([
                    task.id,
                    task.name,
                    task.description,
                    '|'.join(task.tags),
                    task.status,
                    task.created_at,
                    task.started_at or '',
                    task.completed_at or '',
                    task.total_seconds
                ])
        return True

    def _export_html(self, output_path: str) -> bool:
        """Export to HTML report format"""
        stats = self.engine.get_stats(days=30)
        tasks = list(self.engine.tasks.values())
        
        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TimeTrack Report</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 40px 20px;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        .header {{
            text-align: center;
            color: white;
            margin-bottom: 40px;
        }}
        .header h1 {{ font-size: 2.5rem; margin-bottom: 10px; }}
        .header p {{ opacity: 0.9; }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }}
        .stat-card {{
            background: white;
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }}
        .stat-card h3 {{
            color: #666;
            font-size: 0.875rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 8px;
        }}
        .stat-card .value {{
            font-size: 2rem;
            font-weight: bold;
            color: #333;
        }}
        .tasks-section {{
            background: white;
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }}
        .tasks-section h2 {{
            margin-bottom: 20px;
            color: #333;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        th, td {{
            text-align: left;
            padding: 12px;
            border-bottom: 1px solid #eee;
        }}
        th {{
            color: #666;
            font-weight: 600;
            font-size: 0.875rem;
            text-transform: uppercase;
        }}
        .status {{
            display: inline-block;
            padding: 4px 12px;
            border-radius: 20px;
            font-size: 0.75rem;
            font-weight: 600;
        }}
        .status-pending {{ background: #fef3c7; color: #92400e; }}
        .status-running {{ background: #d1fae5; color: #065f46; }}
        .status-paused {{ background: #e0e7ff; color: #3730a3; }}
        .status-completed {{ background: #dbeafe; color: #1e40af; }}
        .tag {{
            display: inline-block;
            background: #f3f4f6;
            padding: 2px 8px;
            border-radius: 4px;
            font-size: 0.75rem;
            margin-right: 4px;
        }}
        .footer {{
            text-align: center;
            color: white;
            opacity: 0.7;
            margin-top: 40px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🕐 TimeTrack Report</h1>
            <p>Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
        
        <div class="stats-grid">
            <div class="stat-card">
                <h3>Total Tasks</h3>
                <div class="value">{stats['total_tasks']}</div>
            </div>
            <div class="stat-card">
                <h3>Completed</h3>
                <div class="value">{stats['completed_tasks']}</div>
            </div>
            <div class="stat-card">
                <h3>Total Time</h3>
                <div class="value">{stats['total_time_formatted']}</div>
            </div>
        </div>
        
        <div class="tasks-section">
            <h2>Task Details</h2>
            <table>
                <thead>
                    <tr>
                        <th>Task</th>
                        <th>Status</th>
                        <th>Tags</th>
                        <th>Time Spent</th>
                    </tr>
                </thead>
                <tbody>
                    {self._generate_task_rows(tasks)}
                </tbody>
            </table>
        </div>
        
        <div class="footer">
            <p>Generated by TimeTrack-CLI v1.0.0</p>
        </div>
    </div>
</body>
</html>"""
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        return True

    def _generate_task_rows(self, tasks) -> str:
        """Generate HTML table rows for tasks"""
        rows = []
        for task in tasks:
            status_class = f"status-{task.status}"
            tags_html = ''.join([f'<span class="tag">{tag}</span>' for tag in task.tags])
            duration = self.engine._format_duration(task.total_seconds)
            
            rows.append(f"""
                <tr>
                    <td>
                        <strong>{task.name}</strong>
                        {f'<br><small style="color:#666">{task.description}</small>' if task.description else ''}
                    </td>
                    <td><span class="status {status_class}">{task.status.upper()}</span></td>
                    <td>{tags_html or '-'}</td>
                    <td>{duration}</td>
                </tr>
            """)
        return ''.join(rows)

    def _task_to_dict(self, task) -> dict:
        """Convert task to dictionary"""
        return {
            'id': task.id,
            'name': task.name,
            'description': task.description,
            'tags': task.tags,
            'status': task.status,
            'created_at': task.created_at,
            'started_at': task.started_at,
            'completed_at': task.completed_at,
            'total_seconds': task.total_seconds,
            'sessions': task.sessions
        }
