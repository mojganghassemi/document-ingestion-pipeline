
import FileUpload from '../components/FileUpload'
import FileSearch from '../components/FileSearch'
import FileTable from '../components/FileTable'

function Home() {
  return (
    <div>
      <h1>Document Management System</h1>

      <hr />

      <section>
        <h2>Upload Document</h2>
        <FileUpload />
      </section>

      <hr />

      <section>
        <h2>Search Documents</h2>
        <FileSearch />
      </section>

      <hr />

      <section>
        <h2>Documents</h2>
        <FileTable />
      </section>

    </div>
  )
}

export default Home
