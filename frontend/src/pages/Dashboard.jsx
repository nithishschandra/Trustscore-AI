import { useEffect, useState } from 'react'
import { getTrustScore } from '../services/api'
import ScoreChart from '../components/ScoreChart'

function Dashboard() {
  const [score, setScore] = useState(null)

  useEffect(() => {
    fetchScore()
  }, [])

  const fetchScore = async () => {
    try {
      const data = await getTrustScore()
      setScore(data)
    } catch (error) {
      console.error('Error fetching score:', error)
    }
  }

  return (
    <div className="container mx-auto p-6">
      <h1 className="text-3xl font-bold mb-6">TrustScore Dashboard</h1>
      {score && <ScoreChart data={score} />}
    </div>
  )
}

export default Dashboard
