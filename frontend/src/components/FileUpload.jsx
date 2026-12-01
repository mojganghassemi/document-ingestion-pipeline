
import { useRef, useState } from 'react'
import { uploadFiles } from '../services/api'
import './FileUpload.css'

function FileUpload() {
  const [files, setFiles] = useState([])
  const [isUploading, setIsUploading] = useState(false)
  const [message, setMessage] = useState('')
  const [error, setError] = useState('')

  const fileInputRef = useRef(null)

  const handleSelectFiles = () => {
    fileInputRef.current.click()
  }

  const handleFileChange = (event) => {
    const selectedFiles = Array.from(event.target.files)

    setFiles((previousFiles) => {
      const newFiles = selectedFiles.filter((newFile) =>
        !previousFiles.some(
          (existingFile) =>
            existingFile.name === newFile.name &&
            existingFile.size === newFile.size &&
            existingFile.lastModified === newFile.lastModified
        )
      )

      return [...previousFiles, ...newFiles]
    })

    setMessage('')
    setError('')
    event.target.value = ''
  }

  const handleRemoveFile = (fileToRemove) => {
    setFiles((previousFiles) =>
      previousFiles.filter((file) => file !== fileToRemove)
    )
  }

  const handleUpload = async () => {
    if (files.length === 0) return

    setIsUploading(true)
    setMessage('')
    setError('')

    try {
      const result = await uploadFiles(files)

      setMessage(
        `${result.uploaded_count} file(s) uploaded successfully.`
      )

      setFiles([])
    } catch (err) {
      setError(err.message || 'Upload failed.')
    } finally {
      setIsUploading(false)
    }
  }

  const formatFileSize = (size) => {
    if (size < 1024) return `${size} B`
    if (size < 1024 * 1024) {
      return `${(size / 1024).toFixed(2)} KB`
    }
    return `${(size / (1024 * 1024)).toFixed(2)} MB`
  }

  return (
    <div className="upload-container">
      <input
        type="file"
        ref={fileInputRef}
        onChange={handleFileChange}
        accept=".pdf,.png,.jpg,.jpeg,.xlsx,.xls,.doc,.docx"
        multiple
        hidden
        disabled={isUploading}
      />

      <button
        type="button"
        onClick={handleSelectFiles}
        disabled={isUploading}
      >
        Select Files
      </button>

      {files.length > 0 && (
        <div className="selected-files">
          <h3>Selected Files ({files.length})</h3>

          <ul>
            {files.map((file) => (
              <li
                key={`${file.name}-${file.size}-${file.lastModified}`}
              >
                <span>
                  {file.name} - {formatFileSize(file.size)}
                </span>

                <button
                  type="button"
                  onClick={() => handleRemoveFile(file)}
                  disabled={isUploading}
                >
                  Remove
                </button>
              </li>
            ))}
          </ul>

          <button
            type="button"
            onClick={() => setFiles([])}
            disabled={isUploading}
          >
            Clear All
          </button>

          <button
            type="button"
            onClick={handleUpload}
            disabled={isUploading || files.length === 0}
          >
            {isUploading ? 'Uploading...' : 'Upload Files'}
          </button>
        </div>
      )}

      {files.length === 0 && <p>No files selected.</p>}

      {message && (
        <p className="upload-success">{message}</p>
      )}

      {error && (
        <p className="upload-error">{error}</p>
      )}
    </div>
  )
}

export default FileUpload
