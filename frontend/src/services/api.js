
const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'

export async function uploadFiles(files) {
  const formData = new FormData()

  files.forEach((file) => {
    formData.append('files', file)
  })

  const response = await fetch(`${API_BASE_URL}/files/upload`, {
    method: 'POST',
    body: formData,
  })

  const contentType = response.headers.get('content-type')
  const result = contentType?.includes('application/json')
    ? await response.json()
    : await response.text()

  if (!response.ok) {
    const message =
      typeof result === 'object'
        ? result.detail || result.message || 'Upload failed'
        : result || 'Upload failed'

    throw new Error(message)
  }

  return result
}

export async function searchFiles(filename) {
  const response = await fetch(
    `${API_BASE_URL}/files/search?filename=${encodeURIComponent(filename)}`
  )

  const result = await response.json()

  if (!response.ok) {
    throw new Error(result.detail || 'Search failed')
  }

  return result
}

export async function downloadFile(fileId, filename) {
  const response = await fetch(
    `${API_BASE_URL}/files/${fileId}/download`
  )

  if (!response.ok) {
    const result = await response.json()
    throw new Error(result.detail || 'Download failed')
  }

  const blob = await response.blob()

  const url = window.URL.createObjectURL(blob)

  const link = document.createElement('a')
  link.href = url
  link.download = filename

  document.body.appendChild(link)
  link.click()
  link.remove()

  window.URL.revokeObjectURL(url)
}
