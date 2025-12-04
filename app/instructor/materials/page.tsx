"use client"

import { useState } from "react"
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"

export default function MaterialsPage() {
  const [materials, setMaterials] = useState([
    {
      id: 1,
      courseCode: "CS101",
      courseName: "Introduction to Programming",
      pdfs: ["Chapter_1.pdf", "Chapter_2.pdf"],
      videos: ["Lecture_1.mp4"],
    },
    {
      id: 2,
      courseCode: "CS301",
      courseName: "Algorithms",
      pdfs: ["Sorting_Algorithms.pdf"],
      videos: [],
    },
  ])

  const [newPdf, setNewPdf] = useState("")
  const [newVideo, setNewVideo] = useState("")
  const [selectedCourse, setSelectedCourse] = useState(1)

  const handleAddPdf = () => {
    if (newPdf) {
      const updatedMaterials = materials.map((m) => (m.id === selectedCourse ? { ...m, pdfs: [...m.pdfs, newPdf] } : m))
      setMaterials(updatedMaterials)
      setNewPdf("")
    }
  }

  const handleAddVideo = () => {
    if (newVideo) {
      const updatedMaterials = materials.map((m) =>
        m.id === selectedCourse ? { ...m, videos: [...m.videos, newVideo] } : m,
      )
      setMaterials(updatedMaterials)
      setNewVideo("")
    }
  }

  const currentMaterial = materials.find((m) => m.id === selectedCourse)

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold mb-2">Course Materials</h1>
        <p className="text-muted-foreground">Upload and manage course materials</p>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Select Course</CardTitle>
        </CardHeader>
        <CardContent>
          <select
            value={selectedCourse}
            onChange={(e) => setSelectedCourse(Number.parseInt(e.target.value))}
            className="w-full px-3 py-2 border border-border rounded-lg bg-background"
          >
            {materials.map((material) => (
              <option key={material.id} value={material.id}>
                {material.courseCode} - {material.courseName}
              </option>
            ))}
          </select>
        </CardContent>
      </Card>

      {currentMaterial && (
        <>
          <Card>
            <CardHeader>
              <CardTitle>PDF Documents</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              <div className="flex gap-2">
                <Input placeholder="Enter PDF filename" value={newPdf} onChange={(e) => setNewPdf(e.target.value)} />
                <Button onClick={handleAddPdf}>Add</Button>
              </div>
              <div className="space-y-2">
                {currentMaterial.pdfs.map((pdf, idx) => (
                  <div key={idx} className="flex justify-between items-center p-2 bg-muted rounded">
                    <span className="text-sm">{pdf}</span>
                    <Button variant="ghost" size="sm">
                      Remove
                    </Button>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle>Videos</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              <div className="flex gap-2">
                <Input
                  placeholder="Enter video filename"
                  value={newVideo}
                  onChange={(e) => setNewVideo(e.target.value)}
                />
                <Button onClick={handleAddVideo}>Add</Button>
              </div>
              <div className="space-y-2">
                {currentMaterial.videos.map((video, idx) => (
                  <div key={idx} className="flex justify-between items-center p-2 bg-muted rounded">
                    <span className="text-sm">{video}</span>
                    <Button variant="ghost" size="sm">
                      Remove
                    </Button>
                  </div>
                ))}
              </div>
            </CardContent>
          </Card>
        </>
      )}
    </div>
  )
}
