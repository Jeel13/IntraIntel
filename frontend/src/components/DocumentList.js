import React, { useEffect, useState } from "react";
import { listDocs } from "../api/listDocs";
import { Box, Typography, List, ListItem, ListItemButton } from "@mui/material";

function DocumentList({ onSelectDoc, refreshSignal, selectedDoc }) {
  const [docs, setDocs] = useState([]);

  const fetchDocs = async () => {
    try {
      const res = await listDocs();
      setDocs(res.documents);
    } catch (error) {
      console.error("Error fetching docs:", error);
    }
  };

  useEffect(() => {
    fetchDocs();
  }, [refreshSignal]);

  return (
    <Box mt={4}>
      <Typography variant="h6">Uploaded Documents</Typography>
      <List>
        {docs.map((doc, idx) => (
          <ListItem key={idx} disablePadding>
            <ListItemButton
              selected={selectedDoc === doc}
              onClick={() => onSelectDoc(doc)}
            >
              {doc}
            </ListItemButton>
          </ListItem>
        ))}
      </List>
    </Box>
  );
}

export default DocumentList;
