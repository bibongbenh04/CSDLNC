"use client"

import { useState } from "react"
import { Card, CardContent } from "@/components/ui/card"
import { Button } from "@/components/ui/button"

export default function DepartmentsPage() {
  const [departments, setDepartments] = useState([
    { id: 1, code: "CS", name: "Computer Science", faculty: "Engineering", status: "active" },
    { id: 2, code: "MATH", name: "Mathematics", faculty: "Science", status: "active" },
    { id: 3, code: "ENG", name: "English", faculty: "Liberal Arts", status: "active" },
    { id: 4, code: "PHYS", name: "Physics", faculty: "Science", status: "active" },
  ])

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Department Management</h1>
        <Button>Add Department</Button>
      </div>

      <div className="grid gap-4">
        {departments.map((dept) => (
          <Card key={dept.id}>
            <CardContent className="pt-6">
              <div className="flex justify-between items-start">
                <div>
                  <h3 className="font-semibold text-lg">{dept.code}</h3>
                  <p className="text-foreground font-medium mt-1">{dept.name}</p>
                  <p className="text-sm text-muted-foreground mt-2">Faculty: {dept.faculty}</p>
                </div>
                <div className="flex gap-2">
                  <Button variant="outline" size="sm">
                    Edit
                  </Button>
                  <Button variant="outline" size="sm">
                    Delete
                  </Button>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}
