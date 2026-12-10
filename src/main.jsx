
import React from "react";
import { createRoot } from "react-dom/client";
import { Excalidraw } from "@excalidraw/excalidraw";
import "@excalidraw/excalidraw/index.css";

function App() {
    const [data, setData] = React.useState(null);
    const [error, setError] = React.useState(null);

    React.useEffect(() => {
        fetch(`${import.meta.env.BASE_URL}flow.excalidraw`)
            .then(response => {
                if (!response.ok) {
                    throw new Error("Architecture file not found");
                }
                return response.json();
            })
            .then(setData)
            .catch(err => setError(err.message));
    }, []);

    if (error) return <p>{error}</p>;
    if (!data) return <p>Loading architecture...</p>;

    return (
        <div style={{ height: "100vh", width: "100%" }}>
            <Excalidraw
                initialData={data}
                viewModeEnabled={true}
                interaction={{
                    enabled: {
                        navigation: true
                    }
                }}
            />
        </div>
    );
}

createRoot(document.getElementById("root"))
    .render(<App />);
