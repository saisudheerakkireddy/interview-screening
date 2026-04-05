import React, { useState } from 'react';
import type { ChangeEvent } from 'react';
import { api } from '../services/api';

const UploadQuestions: React.FC = () => {
  const [file, setFile] = useState<File | null>(null);
  const [message, setMessage] = useState<string>('');
  const [loading, setLoading] = useState<boolean>(false);

  const handleFileChange = (e: ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files.length > 0) {
      setFile(e.target.files[0]);
    }
  };

  const handleUpload = async () => {
    if (!file) {
      setMessage("Please select an Excel (.xlsx) file first.");
      return;
    }

    setLoading(true);
    setMessage('');

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await api.post("/api/admin/upload-questions", formData, {
        headers: {
          "X-Auth-Role": "admin",
          "Content-Type": "multipart/form-data",
        },
      });
      const data = response.data;

      setMessage(`Success: ${data.message}`);
    } catch (error: any) {
      setMessage(`Error: ${error?.response?.data?.detail || error.message}`);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white rounded-2xl border border-gray-200 shadow-sm p-6">
      <h2 className="text-lg font-semibold text-gray-900 mb-2">Upload Question Bank</h2>
      <p className="text-sm text-gray-500 mb-6">Upload a formatted `.xlsx` file to bulk import questions into the platform.</p>

      <div className="mb-4">
        <label
          htmlFor="file_input"
          className={`border-2 border-dashed rounded-2xl p-10 text-center cursor-pointer transition-all duration-200 block ${
            message.startsWith("Success")
              ? "bg-green-50 border-green-300 text-green-600"
              : "border-gray-300 hover:border-blue-400 hover:bg-blue-50/30"
          }`}
        >
          <svg className="w-8 h-8 mx-auto mb-3 text-gray-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12" />
          </svg>
          <p className="text-sm text-gray-500">Drag & drop or click to upload</p>
          <p className="text-xs text-gray-400 mt-1">Accepted format: .xlsx</p>
          {file && <p className="text-xs text-blue-600 mt-2 font-medium">{file.name}</p>}
        </label>
        <input
          className="hidden"
          id="file_input"
          type="file"
          accept=".xlsx"
          onChange={handleFileChange}
        />
      </div>

      <button
        onClick={handleUpload}
        disabled={loading}
        className="w-full bg-blue-500 hover:bg-blue-600 text-white font-semibold py-3 px-6 rounded-xl transition-colors duration-150 shadow-sm hover:shadow-md disabled:opacity-70 disabled:cursor-not-allowed"
      >
        {loading ? "Uploading..." : "Import to Database"}
      </button>

      {message && (
        <div className={`mt-4 p-3 rounded-xl text-sm border ${message.startsWith("Success") ? "bg-green-50 border-green-300 text-green-600" : "bg-red-50 border-red-200 text-red-600"}`}>
          {message}
        </div>
      )}
    </div>
  );
};

export default UploadQuestions;
