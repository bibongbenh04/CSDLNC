"use client"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export default function CoursesPage() {
  const [courses, setCourses] = useState([
    {
      id: "CS101",
      code: "CS101",
      name: "Introduction to Programming",
      department: "Computer Science",
      credits: 3,
      status: "active",
    },
    { id: "CS301", code: "CS301", name: "Algorithms", department: "Computer Science", credits: 3, status: "active" },
    { id: "MATH201", code: "MATH201", name: "Calculus II", department: "Mathematics", credits: 4, status: "active" },
    {
      id: "ENG101",
      code: "ENG101",
      name: "English Communication",
      department: "English",
      credits: 2,
      status: "active",
    },
  ])

  const [searchTerm, setSearchTerm] = useState("")

  const filteredCourses = courses.filter(
    (c) =>
      c.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      c.code.includes(searchTerm) ||
      c.department.includes(searchTerm),
  )

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Course Management</h1>
        <Button>Add Course</Button>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Search Courses</CardTitle>
        </CardHeader>
        <CardContent>
          <Input
            placeholder="Search by course name, code, or department..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Course List ({filteredCourses.length})</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-border">
                  <th className="text-left p-3 font-semibold">Code</th>
                  <th className="text-left p-3 font-semibold">Name</th>
                  <th className="text-left p-3 font-semibold">Department</th>
                  <th className="text-center p-3 font-semibold">Credits</th>
                  <th className="text-left p-3 font-semibold">Status</th>
                  <th className="text-center p-3 font-semibold">Actions</th>
                </tr>
              </thead>
              <tbody>
                {filteredCourses.map((course) => (
                  <tr key={course.id} className="border-b border-border hover:bg-muted/50">
                    <td className="p-3 font-semibold">{course.code}</td>
                    <td className="p-3">{course.name}</td>
                    <td className="p-3">{course.department}</td>
                    <td className="p-3 text-center">{course.credits}</td>
                    <td className="p-3">
                      <span className="px-2 py-1 rounded text-xs font-semibold bg-green-100 text-green-800">
                        {course.status}
                      </span>
                    </td>
                    <td className="p-3 text-center">
                      <Button variant="ghost" size="sm">
                        Edit
                      </Button>
                      <Button variant="ghost" size="sm">
                        Delete
                      </Button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
