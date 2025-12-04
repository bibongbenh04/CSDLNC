"use client"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"

export default function RegistrationPage() {
  const [availableCourses, setAvailableCourses] = useState([
    {
      id: 1,
      code: "CS301",
      name: "Algorithms",
      instructor: "Dr. Hoang Van E",
      credits: 3,
      group: 1,
      slots: 30,
      registered: 28,
      semester: "2024-2",
    },
    {
      id: 2,
      code: "DB301",
      name: "Database Design",
      instructor: "Prof. Ly Thi F",
      credits: 3,
      group: 1,
      slots: 25,
      registered: 25,
      semester: "2024-2",
    },
    {
      id: 3,
      code: "WEB301",
      name: "Web Development",
      instructor: "Dr. Dang Van G",
      credits: 3,
      group: 2,
      slots: 35,
      registered: 30,
      semester: "2024-2",
    },
    {
      id: 4,
      code: "AI301",
      name: "Artificial Intelligence",
      instructor: "Prof. Vu Thi H",
      credits: 4,
      group: 1,
      slots: 20,
      registered: 18,
      semester: "2024-2",
    },
  ])

  const [registered, setRegistered] = useState<number[]>([])

  const handleRegister = (courseId: number) => {
    if (!registered.includes(courseId)) {
      setRegistered([...registered, courseId])
      console.log("[v0] Course registered:", courseId)
    }
  }

  const handleUnregister = (courseId: number) => {
    setRegistered(registered.filter((id) => id !== courseId))
    console.log("[v0] Course unregistered:", courseId)
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold mb-2">Course Registration</h1>
        <p className="text-muted-foreground">Register for courses in semester 2024-2</p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Available Courses</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            {availableCourses.map((course) => {
              const isRegistered = registered.includes(course.id)
              const isFullSlots = course.registered >= course.slots

              return (
                <div
                  key={course.id}
                  className="flex justify-between items-start p-4 border border-border rounded-lg hover:bg-muted/50 transition-colors"
                >
                  <div className="flex-1">
                    <div className="flex items-center gap-2 mb-2">
                      <h3 className="font-semibold">
                        {course.code} - {course.name}
                      </h3>
                      {isRegistered && <Badge>Registered</Badge>}
                      {isFullSlots && !isRegistered && <Badge variant="secondary">Full</Badge>}
                    </div>
                    <p className="text-sm text-muted-foreground">Instructor: {course.instructor}</p>
                    <p className="text-sm text-muted-foreground">
                      Group {course.group} • {course.credits} credits
                    </p>
                    <p className="text-xs text-muted-foreground mt-1">
                      Registered: {course.registered}/{course.slots}
                    </p>
                  </div>
                  <Button
                    onClick={() => (isRegistered ? handleUnregister(course.id) : handleRegister(course.id))}
                    variant={isRegistered ? "destructive" : "default"}
                    disabled={isFullSlots && !isRegistered}
                    size="sm"
                  >
                    {isRegistered ? "Cancel" : "Register"}
                  </Button>
                </div>
              )
            })}
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
