"use client"

import { useState } from "react"
import { Card, CardContent } from "@/components/ui/card"

export default function GradesPage() {
  const [grades, setGrades] = useState([
    {
      id: 1,
      code: "CS101",
      name: "Introduction to Programming",
      attendance: 9,
      midterm: 8.5,
      final: 8.8,
      gpa: 8.7,
    },
    {
      id: 2,
      code: "MATH201",
      name: "Calculus II",
      attendance: 10,
      midterm: 9.0,
      final: 9.2,
      gpa: 9.1,
    },
    {
      id: 3,
      code: "ENG101",
      name: "English Communication",
      attendance: 8,
      midterm: 7.5,
      final: 7.8,
      gpa: 7.7,
    },
  ])

  const getGradeColor = (gpa: number) => {
    if (gpa >= 8.5) return "bg-green-100 text-green-800"
    if (gpa >= 7.5) return "bg-blue-100 text-blue-800"
    if (gpa >= 6.5) return "bg-yellow-100 text-yellow-800"
    return "bg-red-100 text-red-800"
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold mb-2">My Grades</h1>
        <p className="text-muted-foreground">View your course grades and GPA</p>
      </div>

      <div className="space-y-3">
        {grades.map((grade) => (
          <Card key={grade.id}>
            <CardContent className="pt-6">
              <div className="flex justify-between items-start mb-4">
                <div>
                  <h3 className="font-semibold">{grade.code}</h3>
                  <p className="text-sm text-muted-foreground">{grade.name}</p>
                </div>
                <div className={`px-3 py-1 rounded-lg text-sm font-semibold ${getGradeColor(grade.gpa)}`}>
                  {grade.gpa.toFixed(1)}
                </div>
              </div>

              <div className="grid grid-cols-3 gap-4">
                <div>
                  <p className="text-xs text-muted-foreground mb-1">Attendance</p>
                  <p className="text-lg font-semibold">{grade.attendance}/10</p>
                </div>
                <div>
                  <p className="text-xs text-muted-foreground mb-1">Midterm</p>
                  <p className="text-lg font-semibold">{grade.midterm.toFixed(1)}/10</p>
                </div>
                <div>
                  <p className="text-xs text-muted-foreground mb-1">Final</p>
                  <p className="text-lg font-semibold">{grade.final.toFixed(1)}/10</p>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}
