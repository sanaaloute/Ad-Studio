'use client'

import { useEffect, useState } from 'react'
import { useRouter, useParams } from 'next/navigation'
import { useAuthStore } from '@/lib/store'
import api from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import Navbar from '@/components/Navbar'
import { motion } from 'framer-motion'
import { Sparkles, Download } from 'lucide-react'

interface Template {
  id: number
  name: string
  width: number
  height: number
  background_color: string
}

interface AISuggestion {
  headline: string
  subheadline: string
  cta: string
}

export default function EditorPage() {
  const router = useRouter()
  const params = useParams()
  const { token } = useAuthStore()
  const templateId = params?.id as string

  const [template, setTemplate] = useState<Template | null>(null)
  const [headline, setHeadline] = useState('')
  const [subheadline, setSubheadline] = useState('')
  const [cta, setCta] = useState('Get Started')
  const [primaryColor, setPrimaryColor] = useState('#ffffff')
  const [secondaryColor, setSecondaryColor] = useState('#000000')
  const [productImage, setProductImage] = useState<File | null>(null)
  const [imagePreview, setImagePreview] = useState<string | null>(null)
  const [aiSuggestions, setAiSuggestions] = useState<AISuggestion[]>([])
  const [loading, setLoading] = useState(false)
  const [exporting, setExporting] = useState(false)

  useEffect(() => {
    if (!token) {
      router.push('/login')
      return
    }

    const fetchTemplate = async () => {
      try {
        const response = await api.get(`/templates/${templateId}`)
        setTemplate(response.data)
        setPrimaryColor(response.data.background_color)
      } catch (error) {
        console.error('Failed to fetch template:', error)
      }
    }

    if (templateId) {
      fetchTemplate()
    }
  }, [token, templateId, router])

  const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0]
    if (file) {
      setProductImage(file)
      const reader = new FileReader()
      reader.onloadend = () => {
        setImagePreview(reader.result as string)
      }
      reader.readAsDataURL(file)
    }
  }

  const handleGenerateAI = async () => {
    if (!headline.trim()) {
      alert('Please enter a product description first')
      return
    }

    setLoading(true)
    try {
      const response = await api.post('/ai/suggestions', {
        product_description: headline,
        target_audience: 'general audience',
      })
      setAiSuggestions(response.data.suggestions)
    } catch (error) {
      console.error('Failed to generate AI suggestions:', error)
      alert('Failed to generate suggestions. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const applySuggestion = (suggestion: AISuggestion) => {
    setHeadline(suggestion.headline)
    setSubheadline(suggestion.subheadline)
    setCta(suggestion.cta)
  }

  const handleExport = async () => {
    if (!template) return

    setExporting(true)
    try {
      const formData = new FormData()
      formData.append('template_id', template.id.toString())
      formData.append('headline', headline || 'Your Headline')
      formData.append('subheadline', subheadline || '')
      formData.append('cta', cta || 'Get Started')
      formData.append('primary_color', primaryColor)
      formData.append('secondary_color', secondaryColor)
      if (productImage) {
        formData.append('image_file', productImage)
      }

      const response = await api.post('/banner/export', formData, {
        responseType: 'blob',
      })

      // Download the file
      const url = window.URL.createObjectURL(new Blob([response.data]))
      const link = document.createElement('a')
      link.href = url
      link.setAttribute('download', 'banner.png')
      document.body.appendChild(link)
      link.click()
      link.remove()
    } catch (error) {
      console.error('Failed to export banner:', error)
      alert('Failed to export banner. Please try again.')
    } finally {
      setExporting(false)
    }
  }

  if (!template) {
    return (
      <div className="min-h-screen bg-gray-50">
        <Navbar />
        <div className="container mx-auto px-4 py-8">
          <div>Loading template...</div>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Navbar />
      <div className="container mx-auto px-4 py-8">
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Panel - Controls */}
          <div className="lg:col-span-1">
            <Card>
              <CardHeader>
                <CardTitle>Banner Settings</CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                <div>
                  <label className="text-sm font-medium mb-2 block">Product Image</label>
                  <Input
                    type="file"
                    accept="image/*"
                    onChange={handleImageUpload}
                    className="cursor-pointer"
                  />
                </div>
                <div>
                  <label className="text-sm font-medium mb-2 block">Headline</label>
                  <Input
                    value={headline}
                    onChange={(e) => setHeadline(e.target.value)}
                    placeholder="Enter headline"
                  />
                </div>
                <div>
                  <label className="text-sm font-medium mb-2 block">Subheadline</label>
                  <Input
                    value={subheadline}
                    onChange={(e) => setSubheadline(e.target.value)}
                    placeholder="Enter subheadline"
                  />
                </div>
                <div>
                  <label className="text-sm font-medium mb-2 block">Call to Action</label>
                  <Input
                    value={cta}
                    onChange={(e) => setCta(e.target.value)}
                    placeholder="Get Started"
                  />
                </div>
                <div>
                  <label className="text-sm font-medium mb-2 block">Primary Color</label>
                  <Input
                    type="color"
                    value={primaryColor}
                    onChange={(e) => setPrimaryColor(e.target.value)}
                  />
                </div>
                <div>
                  <label className="text-sm font-medium mb-2 block">Text Color</label>
                  <Input
                    type="color"
                    value={secondaryColor}
                    onChange={(e) => setSecondaryColor(e.target.value)}
                  />
                </div>
                <Button
                  onClick={handleGenerateAI}
                  disabled={loading}
                  className="w-full"
                  variant="outline"
                >
                  <Sparkles className="h-4 w-4 mr-2" />
                  {loading ? 'Generating...' : 'Generate AI Suggestions'}
                </Button>
                <Button
                  onClick={handleExport}
                  disabled={exporting}
                  className="w-full"
                >
                  <Download className="h-4 w-4 mr-2" />
                  {exporting ? 'Exporting...' : 'Export as PNG'}
                </Button>
              </CardContent>
            </Card>
          </div>

          {/* Center Panel - Preview */}
          <div className="lg:col-span-1">
            <Card>
              <CardHeader>
                <CardTitle>Live Preview</CardTitle>
              </CardHeader>
              <CardContent>
                <div
                  className="relative rounded-lg overflow-hidden border-2 border-gray-200"
                  style={{
                    width: '100%',
                    aspectRatio: `${template.width} / ${template.height}`,
                    backgroundColor: primaryColor,
                    maxWidth: '100%',
                  }}
                >
                  {imagePreview && (
                    <img
                      src={imagePreview}
                      alt="Product"
                      className="absolute right-4 top-1/2 transform -translate-y-1/2 max-w-[40%] max-h-[60%] object-contain"
                    />
                  )}
                  <div className="absolute inset-0 flex flex-col items-center justify-center p-8 text-center">
                    {headline && (
                      <h2
                        className="text-3xl font-bold mb-4"
                        style={{ color: secondaryColor }}
                      >
                        {headline}
                      </h2>
                    )}
                    {subheadline && (
                      <p
                        className="text-xl mb-6"
                        style={{ color: secondaryColor }}
                      >
                        {subheadline}
                      </p>
                    )}
                    {cta && (
                      <button
                        className="px-6 py-3 rounded-lg font-bold border-2"
                        style={{
                          backgroundColor: primaryColor,
                          color: secondaryColor,
                          borderColor: secondaryColor,
                        }}
                      >
                        {cta}
                      </button>
                    )}
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>

          {/* Right Panel - AI Suggestions */}
          <div className="lg:col-span-1">
            <Card>
              <CardHeader>
                <CardTitle>AI Suggestions</CardTitle>
              </CardHeader>
              <CardContent>
                {aiSuggestions.length === 0 ? (
                  <p className="text-sm text-gray-500 text-center py-8">
                    Click "Generate AI Suggestions" to get creative ideas
                  </p>
                ) : (
                  <div className="space-y-4">
                    {aiSuggestions.map((suggestion, index) => (
                      <motion.div
                        key={index}
                        initial={{ opacity: 0, x: 20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ delay: index * 0.1 }}
                      >
                        <Card className="border-gray-200">
                          <CardContent className="p-4 space-y-2">
                            <div>
                              <p className="font-semibold text-sm">{suggestion.headline}</p>
                              <p className="text-xs text-gray-600">{suggestion.subheadline}</p>
                              <p className="text-xs text-gray-500 mt-1">{suggestion.cta}</p>
                            </div>
                            <Button
                              size="sm"
                              variant="outline"
                              onClick={() => applySuggestion(suggestion)}
                              className="w-full"
                            >
                              Use This
                            </Button>
                          </CardContent>
                        </Card>
                      </motion.div>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  )
}

