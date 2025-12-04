"use client"

import type React from "react"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export default function GradeManagementPage() {
  const [selectedCourse, setSelectedCourse] = useState("CS101")
  const [grades, setGrades] = useState([
    { studentId: "SV001", name: "Nguyen Van A", attendance: 9, midterm: 8.5, final: 8.8 },
    { studentId: "SV002", name: "Tran Thi B", attendance: 10, midterm: 9.0, final: 9.2 },
    { studentId: "SV003", name: "Le Van C", attendance: 7, midterm: 7.2, final: 7.5 },
    { studentId: "SV004", name: "Pham Thi D", attendance: 8, midterm: 8.3, final: 8.6 },
  ])

  const courses = ["CS101", "CS301", "DB301", "WEB301"]

  const handleGradeChange = (idx: number, field: string, value: string) => {
    const newGrades = [...grades]
    newGrades[idx] = { ...newGrades[idx], [field]: Number.parseFloat(value) || 0 }
    setGrades(newGrades)
  }

  const handleUploadFile = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files
    if (files) {
      console.log("[v0] File uploaded:", files[0].name)
    }
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold mb-2">Grade Management</h1>
        <p className="text-muted-foreground">Enter and manage student grades</p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Select Course</CardTitle>
        </CardHeader>
        <CardContent>
          <select
            value={selectedCourse}
            onChange={(e) => setSelectedCourse(e.target.value)}
            className="w-full px-3 py-2 border border-border rounded-lg bg-background"
          >
            {courses.map((course) => (
              <option key={course} value={course}>
                {course}
              </option>
            ))}
          </select>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <div className="flex justify-between items-center">
            <CardTitle>Student Grades - {selectedCourse}</CardTitle>
            <div>
              <input
                type="file"
                accept=".pdf,.jpg,.png"
                onChange={handleUploadFile}
                className="hidden"
                id="fileUpload"
              />
              <label htmlFor="fileUpload">
                <Button as="span" variant="outline" size="sm">
                  Upload Scan
                </Button>
              </label>
            </div>
          </div>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-border">
                  <th className="text-left p-3 font-semibold">Student ID</th>
                  <th className="text-left p-3 font-semibold">Name</th>
                  <th className="text-center p-3 font-semibold">Attendance</th>
                  <th className="text-center p-3 font-semibold">Midterm</th>
                  <th className="text-center p-3 font-semibold">Final</th>
                </tr>
              </thead>
              <tbody>
                {grades.map((grade, idx) => (
                  <tr key={idx} className="border-b border-border hover:bg-muted/50">
                    <td className="p-3">{grade.studentId}</td>
                    <td className="p-3">{grade.name}</td>
                    <td className="p-3">
                      <Input
                        type="number"
                        min="0"
                        max="10"
                        value={grade.attendance}
                        onChange={(e) => handleGradeChange(idx, "attendance", e.target.value)}
                        className="w-20 text-center"
                      />
                    </td>
                    <td className="p-3">
                      <Input
                        type="number"
                        min="0"
                        max="10"
                        step="0.1"
                        value={grade.midterm}
                        onChange={(e) => handleGradeChange(idx, "midterm", e.target.value)}
                        className="w-20 text-center"
                      />
                    </td>
                    <td className="p-3">
                      <Input
                        type="number"
                        min="0"
                        max="10"
                        step="0.1"
                        value={grade.final}
                        onChange={(e) => handleGradeChange(idx, "final", e.target.value)}
                        className="w-20 text-center"
                      />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <Button className="mt-4">Save Grades</Button>
        </CardContent>
      </Card>
    </div>
  )
}
