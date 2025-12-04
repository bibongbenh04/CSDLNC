"use client"

import { Card, CardContent } from "@/components/ui/card"

export default function InstructorCoursesPage() {
  const courses = [
    {
      id: 1,
      code: "CS101",
      name: "Introduction to Programming",
      semester: "2024-2",
      students: 35,
      credits: 3,
    },
    {
      id: 2,
      code: "CS301",
      name: "Algorithms",
      semester: "2024-2",
      students: 28,
      credits: 3,
    },
    {
      id: 3,
      code: "DB301",
      name: "Database Design",
      semester: "2024-2",
      students: 32,
      credits: 3,
    },
    {
      id: 4,
      code: "WEB301",
      name: "Web Development",
      semester: "2024-2",
      students: 30,
      credits: 3,
    },
  ]

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">My Courses</h1>

      <div className="grid gap-4">
        {courses.map((course) => (
          <Card key={course.id} className="hover:shadow-md transition-shadow">
            <CardContent className="pt-6">
              <div className="flex justify-between items-start">
                <div>
                  <h3 className="text-lg font-semibold">{course.code}</h3>
                  <p className="text-foreground font-medium mt-1">{course.name}</p>
                  <div className="flex gap-4 mt-3 text-sm text-muted-foreground">
                    <span>Semester: {course.semester}</span>
                    <span>{course.credits} credits</span>
                  </div>
                </div>
                <div className="text-right">
                  <p className="text-2xl font-bold text-primary">{course.students}</p>
                  <p className="text-xs text-muted-foreground">Registered Students</p>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}
