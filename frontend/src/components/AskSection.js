import React, { useState } from "react";
import { Box, Typography, TextField, Button } from "@mui/material";
import { askQuestion } from "../api/ask";

function AskSection({ selectedDoc }) {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const handleAsk = async () => {
  if (!question) return;
  setLoading(true);

  try {
      const formData = new FormData();
      formData.append("question", question);
      if (selectedDoc) formData.append("document", selectedDoc);

      const res = await fetch("http://localhost:8000/ask", {
        method: "POST",
        body: formData,
      });
      const data = await res.json();
      setAnswer(data.answer);
    } catch (error) {
      console.error(error);
      setAnswer("Error fetching answer.");
    }

    setLoading(false);
  };

  return (
    <Box mb={2}>
      <Typography variant="h6">Ask a Question</Typography>
      {selectedDoc && (
        <Typography variant="body2" color="text.secondary">
          Currently querying: <strong>{selectedDoc}</strong>
        </Typography>
      )}

      <Box display="flex" gap={2} mt={2}>
        <TextField
          fullWidth
          label="Ask your question"
          variant="outlined"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
        />
        <Button variant="contained" onClick={handleAsk} disabled={loading}>
          {loading ? "Asking..." : "Ask"}
        </Button>
      </Box>

      {answer && (
        <Box mt={2}>
          <Typography variant="h6">Answer:</Typography>
          <Typography>{answer}</Typography>
        </Box>
      )}
    </Box>
  );
}

export default AskSection;
