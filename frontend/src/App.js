import React, { useState } from "react";
import { Container, Paper, Typography } from "@mui/material";
import UploadSection from "./components/UploadSection";
import AskSection from "./components/AskSection";
import DocumentList from "./components/DocumentList";

function App() {
  const [selectedDoc, setSelectedDoc] = useState(null);
  const [refreshSignal, setRefreshSignal] = useState(0);


  return (
    <Container maxWidth="md" sx={{ mt: 4 }}>
      <Paper elevation={3} sx={{ p: 4 }}>
        <Typography variant="h4" gutterBottom>
          IntraIntel
        </Typography>

        <UploadSection onUploadSuccess={() => setRefreshSignal(r => r + 1)} />

        <DocumentList 
          onSelectDoc={setSelectedDoc} 
          refreshSignal={refreshSignal} 
          selectedDoc={selectedDoc}
        />

        <AskSection selectedDoc={selectedDoc} />
      </Paper>
    </Container>
  );
}

export default App;
