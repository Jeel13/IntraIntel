import React, { useState } from "react";
import { Box, Button, Typography } from "@mui/material";
import { uploadFile } from "../api/upload";

function UploadSection({ onUploadSuccess }) {
  const [file, setFile] = useState(null);
  const [uploadMessage, setUploadMessage] = useState("");

  const handleFileChange = (e) => {
    setFile(e.target.files[0]);
  };

  const handleUpload = async () => {
    if (!file) return;

    try {
      const data = await uploadFile(file);
      setUploadMessage(`${data.filename} uploaded. ${data.chunks_added} chunks added.`);
      setFile(null);

      if (onUploadSuccess) {
        onUploadSuccess();
      }
    } catch (error) {
      console.error(error);
      setUploadMessage("Upload failed. Please try again.");
    }
  };

  return (
    <Box mb={4}>
      <Typography variant="h6">Upload a Document</Typography>

      <Box display="flex" alignItems="center" gap={2} mt={2}>
        <input
          id="file-upload"
          type="file"
          accept=".txt,.pdf,.md"
          style={{ display: "none" }}
          onChange={handleFileChange}
        />

        <label htmlFor="file-upload">
          <Button variant="outlined" component="span">
            Choose File
          </Button>
        </label>

        <Button variant="contained" onClick={handleUpload} disabled={!file}>
          Upload
        </Button>
      </Box>

      {file && (
        <Typography variant="body2" mt={1}>
          Selected: {file.name}
        </Typography>
      )}

      {uploadMessage && (
        <Typography variant="body2" color="textSecondary" mt={1}>
          {uploadMessage}
        </Typography>
      )}
    </Box>
  );
}

export default UploadSection;
