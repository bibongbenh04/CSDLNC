"use client"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export default function InstructorsPage() {
  const [instructors, setInstructors] = useState([
    {
      id: "GV001",
      name: "Dr. Nguyen Van A",
      email: "nguyena@faculty.edu.vn",
      department: "Computer Science",
      status: "active",
    },
    {
      id: "GV002",
      name: "Prof. Tran Thi B",
      email: "tranb@faculty.edu.vn",
      department: "Mathematics",
      status: "active",
    },
    {
      id: "GV003",
      name: "Dr. Le Van C",
      email: "levc@faculty.edu.vn",
      department: "Computer Science",
      status: "active",
    },
    { id: "GV004", name: "Prof. Pham Thi D", email: "phamd@faculty.edu.vn", department: "English", status: "inactive" },
  ])

  const [searchTerm, setSearchTerm] = useState("")

  const filteredInstructors = instructors.filter(
    (i) =>
      i.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      i.id.includes(searchTerm) ||
      i.email.includes(searchTerm),
  )

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Instructor Management</h1>
        <Button>Add Instructor</Button>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Search Instructors</CardTitle>
        </CardHeader>
        <CardContent>
          <Input
            placeholder="Search by name, ID, or email..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Instructor List ({filteredInstructors.length})</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-border">
                  <th className="text-left p-3 font-semibold">ID</th>
                  <th className="text-left p-3 font-semibold">Name</th>
                  <th className="text-left p-3 font-semibold">Email</th>
                  <th className="text-left p-3 font-semibold">Department</th>
                  <th className="text-left p-3 font-semibold">Status</th>
                  <th className="text-center p-3 font-semibold">Actions</th>
                </tr>
              </thead>
              <tbody>
                {filteredInstructors.map((instructor) => (
                  <tr key={instructor.id} className="border-b border-border hover:bg-muted/50">
                    <td className="p-3">{instructor.id}</td>
                    <td className="p-3">{instructor.name}</td>
                    <td className="p-3">{instructor.email}</td>
                    <td className="p-3">{instructor.department}</td>
                    <td className="p-3">
                      <span
                        className={`px-2 py-1 rounded text-xs font-semibold ${
                          instructor.status === "active" ? "bg-green-100 text-green-800" : "bg-gray-100 text-gray-800"
                        }`}
                      >
                        {instructor.status}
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
