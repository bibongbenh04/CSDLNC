"use client"

import { useState } from "react"
import { Card, CardContent } from "@/components/ui/card"
import { Badge } from "@/components/ui/badge"

export default function CoursesPage() {
  const [courses, setCourses] = useState([
    {
      id: 1,
      code: "CS101",
      name: "Introduction to Programming",
      instructor: "Dr. Nguyen Van A",
      credits: 3,
      status: "active",
      semester: "2024-2",
    },
    {
      id: 2,
      code: "MATH201",
      name: "Calculus II",
      instructor: "Prof. Tran Thi B",
      credits: 4,
      status: "active",
      semester: "2024-2",
    },
    {
      id: 3,
      code: "CS201",
      name: "Data Structures",
      instructor: "Dr. Le Van C",
      credits: 3,
      status: "completed",
      semester: "2024-1",
    },
    {
      id: 4,
      code: "ENG101",
      name: "English Communication",
      instructor: "Prof. Pham Thi D",
      credits: 2,
      status: "active",
      semester: "2024-2",
    },
  ])

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">My Courses</h1>

      <div className="grid gap-4">
        {courses.map((course) => (
          <Card key={course.id} className="hover:shadow-md transition-shadow">
            <CardContent className="pt-6">
              <div className="flex justify-between items-start mb-3">
                <div>
                  <div className="flex items-center gap-2">
                    <h3 className="text-lg font-semibold">{course.code}</h3>
                    <Badge variant={course.status === "active" ? "default" : "secondary"}>
                      {course.status === "active" ? "Active" : "Completed"}
                    </Badge>
                  </div>
                  <p className="text-foreground font-medium mt-1">{course.name}</p>
                </div>
                <div className="text-right">
                  <p className="text-sm text-muted-foreground">{course.credits} credits</p>
                  <p className="text-xs text-muted-foreground">{course.semester}</p>
                </div>
              </div>
              <p className="text-sm text-muted-foreground">Instructor: {course.instructor}</p>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}
