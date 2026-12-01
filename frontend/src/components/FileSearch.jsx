
import { useState } from 'react'
import { searchFiles, downloadFile } from '../services/api'

function FileSearch() {
  const [filename, setFilename] = useState('')
  const [results, setResults] = useState([])
  const [isSearching, setIsSearching] = useState(false)
  const [downloadingId, setDownloadingId] = useState(null)
  const [error, setError] = useState('')
  const [message, setMessage] = useState('')

  const handleSearch = async (event) => {
    event.preventDefault()

    if (!filename.trim()) {
      setError('Please enter a filename.')
      setResults([])
      return
    }

    setIsSearching(true)
    setError('')
    setMessage('')
    setResults([])

    try {
      const data = await searchFiles(filename)

      setResults(data.files)

      if (data.files.length === 0) {
        setMessage('No files found.')
      }
    } catch (err) {
      setError(err.message)
    } finally {
      setIsSearching(false)
    }
  }

  const handleDownload = async (file) => {
    setDownloadingId(file.id)
    setError('')

    try {
      await downloadFile(file.id, file.file_name)
    } catch (err) {
      setError(err.message)
    } finally {
      setDownloadingId(null)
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
    <div>
      <form onSubmit={handleSearch}>
        <input
          type="text"
          value={filename}
          onChange={(event) => setFilename(event.target.value)}
          placeholder="Enter filename..."
        />

        <button type="submit" disabled={isSearching}>
          {isSearching ? 'Searching...' : 'Search'}
        </button>
      </form>

      {error && <p style={{ color: 'red' }}>{error}</p>}
      {message && <p>{message}</p>}

      {results.length > 0 && (
        <div>
          <h3>Search Results ({results.length})</h3>

          <table>
            <thead>
              <tr>
                <th>File Name</th>
                <th>Extension</th>
                <th>Size</th>
                <th>Category</th>
                <th>Download</th>
              </tr>
            </thead>

            <tbody>
              {results.map((file) => (
                <tr key={file.id}>
                  <td>{file.file_name}</td>
                  <td>{file.extension}</td>
                  <td>{formatFileSize(file.file_size)}</td>
                  <td>{file.category}</td>
                  <td>
                    <button
                      type="button"
                      onClick={() => handleDownload(file)}
                      disabled={downloadingId === file.id}
                    >
                      {downloadingId === file.id
                        ? 'Downloading...'
                        : 'Download'}
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}

export default FileSearch
