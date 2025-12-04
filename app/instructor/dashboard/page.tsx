"use client"

import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"

export default function InstructorDashboard() {
  const stats = {
    totalCourses: 4,
    totalStudents: 125,
    pendingGrades: 23,
    newMaterials: 5,
  }

  const coursesOverview = [
    { code: "CS101", name: "Intro to Programming", students: 35, status: "Active" },
    { code: "CS301", name: "Algorithms", students: 28, status: "Active" },
    { code: "DB301", name: "Database Design", students: 32, status: "Active" },
    { code: "WEB301", name: "Web Development", students: 30, status: "Active" },
  ]

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">Instructor Dashboard</h1>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium">Teaching Courses</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-primary">{stats.totalCourses}</div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium">Total Students</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-secondary">{stats.totalStudents}</div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium">Pending Grades</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-accent">{stats.pendingGrades}</div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <CardTitle className="text-sm font-medium">New Materials</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{stats.newMaterials}</div>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Courses Overview</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            {coursesOverview.map((course, idx) => (
              <div key={idx} className="flex justify-between items-center p-3 border border-border rounded-lg">
                <div>
                  <p className="font-semibold">{course.code}</p>
                  <p className="text-sm text-muted-foreground">{course.name}</p>
                </div>
                <div className="text-right">
                  <p className="text-sm font-semibold">{course.students} students</p>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
