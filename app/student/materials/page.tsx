"use client"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"

export default function MaterialsPage() {
  const [materials, setMaterials] = useState([
    {
      id: 1,
      courseCode: "CS101",
      courseName: "Introduction to Programming",
      pdfs: ["Chapter_1.pdf", "Chapter_2.pdf", "Assignments.pdf"],
      videos: ["Lecture_1.mp4", "Lecture_2.mp4"],
    },
    {
      id: 2,
      courseCode: "MATH201",
      courseName: "Calculus II",
      pdfs: ["Textbook_Ch5.pdf", "Formula_Sheet.pdf"],
      videos: ["Integration.mp4", "Derivatives.mp4"],
    },
    {
      id: 3,
      courseCode: "ENG101",
      courseName: "English Communication",
      pdfs: ["Writing_Guide.pdf", "Vocabulary_List.pdf"],
      videos: ["Presentation_Skills.mp4"],
    },
  ])

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold mb-2">Course Materials</h1>
        <p className="text-muted-foreground">Download PDFs and watch course videos</p>
      </div>

      <div className="grid gap-4">
        {materials.map((material) => (
          <Card key={material.id}>
            <CardHeader>
              <div>
                <CardTitle>{material.courseCode}</CardTitle>
                <p className="text-sm text-muted-foreground mt-1">{material.courseName}</p>
              </div>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <h4 className="font-semibold mb-2 text-sm">PDF Documents</h4>
                <div className="space-y-2">
                  {material.pdfs.map((pdf, idx) => (
                    <div key={idx} className="flex justify-between items-center p-2 bg-muted rounded">
                      <span className="text-sm">{pdf}</span>
                      <Button variant="ghost" size="sm">
                        Download
                      </Button>
                    </div>
                  ))}
                </div>
              </div>

              <div>
                <h4 className="font-semibold mb-2 text-sm">Videos</h4>
                <div className="space-y-2">
                  {material.videos.map((video, idx) => (
                    <div key={idx} className="flex justify-between items-center p-2 bg-muted rounded">
                      <span className="text-sm">{video}</span>
                      <Button variant="ghost" size="sm">
                        Watch
                      </Button>
                    </div>
                  ))}
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  )
}
