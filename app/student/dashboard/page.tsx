"use client"

import { useState, useEffect } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"

export default function StudentDashboard() {
  const [stats, setStats] = useState({
    registeredCourses: 5,
    completedCourses: 12,
    averageGPA: 3.45,
    activities: 28,
  })

  useEffect(() => {
    // Simulate fetching student data
    console.log("[v0] Loading student dashboard data")
  }, [])

  const recentActivities = [
    { id: 1, action: "Registered for Data Structures", timestamp: "Today" },
    { id: 2, action: "Submitted grade appeal", timestamp: "Yesterday" },
    { id: 3, action: "Downloaded course materials", timestamp: "2 days ago" },
    { id: 4, action: "Viewed course video", timestamp: "3 days ago" },
  ]

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Welcome back, Student!</h1>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium">Registered Courses</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-primary">{stats.registeredCourses}</div>
            <p className="text-xs text-muted-foreground mt-1">This semester</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium">Completed Courses</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-secondary">{stats.completedCourses}</div>
            <p className="text-xs text-muted-foreground mt-1">Total</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium">Average GPA</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-accent">{stats.averageGPA}</div>
            <p className="text-xs text-muted-foreground mt-1">Cumulative</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium">Activities</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.activities}</div>
            <p className="text-xs text-muted-foreground mt-1">Logged</p>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Recent Activity</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            {recentActivities.map((activity) => (
              <div
                key={activity.id}
                className="flex justify-between items-center py-2 border-b border-border last:border-0"
              >
                <span className="text-sm">{activity.action}</span>
                <span className="text-xs text-muted-foreground">{activity.timestamp}</span>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
