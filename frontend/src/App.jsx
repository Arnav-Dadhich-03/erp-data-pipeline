import { useEffect, useState } from 'react';

function App() {
  const [records, setRecords] = useState([]);
  const [stats, setStats] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch the 50 rows from your Java backend
    fetch(`${import.meta.env.VITE_API_BASE_URL}/api/records`)
      .then(res => res.json())
      .then(data => {
        setRecords(data);
        setLoading(false);
      })
      .catch(err => console.error("Error fetching records:", err));

    // Fetch the total count stat
    fetch(`${import.meta.env.VITE_API_BASE_URL}/api/records/stats`)
      .then(res => res.text())
      .then(text => setStats(text))
      .catch(err => console.error("Error fetching stats:", err));
  }, []);

  return (
    <div className="min-h-screen p-8 text-gray-800">
      <div className="max-w-6xl mx-auto">
        
        {/* Header Section */}
        <header className="mb-8 flex justify-between items-end">
          <div>
            <h1 className="text-4xl font-extrabold tracking-tight text-gray-900">ERP Dashboard</h1>
            <p className="text-gray-500 mt-2">Real-time procurement and labor extraction data.</p>
          </div>
          <div className="bg-blue-600 text-white px-6 py-3 rounded-lg shadow-md font-semibold">
            {stats || "Loading stats..."}
          </div>
        </header>

        {/* Data Table Section */}
        <div className="bg-white rounded-xl shadow-lg overflow-hidden border border-gray-100">
          {loading ? (
            <div className="p-10 text-center text-gray-500 animate-pulse">Loading secure data from PostgreSQL...</div>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse">
                <thead>
                  <tr className="bg-gray-50 text-gray-600 text-sm uppercase tracking-wider">
                    <th className="px-6 py-4 font-semibold border-b">Transaction ID</th>
                    <th className="px-6 py-4 font-semibold border-b">Date</th>
                    <th className="px-6 py-4 font-semibold border-b">Vendor Name</th>
                    <th className="px-6 py-4 font-semibold border-b">Material Cost</th>
                    <th className="px-6 py-4 font-semibold border-b">Status</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-gray-100">
                  {records.map((record) => (
                    <tr key={record.transactionId} className="hover:bg-gray-50 transition-colors duration-150">
                      <td className="px-6 py-4 font-medium text-blue-600">{record.transactionId}</td>
                      <td className="px-6 py-4 text-gray-500">{record.date}</td>
                      <td className="px-6 py-4">{record.vendorName}</td>
                      <td className="px-6 py-4 font-mono text-gray-700">
  {new Intl.NumberFormat('en-IN', { style: 'currency', currency: 'INR' }).format(record.materialCost)}
</td>
                      <td className="px-6 py-4">
                        <span className={`px-3 py-1 text-xs font-bold rounded-full ${
                          record.status === 'Completed' ? 'bg-green-100 text-green-700' :
                          record.status === 'Pending' ? 'bg-yellow-100 text-yellow-700' :
                          record.status === 'Cancelled' ? 'bg-red-100 text-red-700' :
                          'bg-blue-100 text-blue-700'
                        }`}>
                          {record.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>

      </div>
    </div>
  );
}

export default App;