import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import { Link } from "react-router-dom";
import Table from 'react-bootstrap/Table';

function SeriesMetadata() {
    const { seriesUid } = useParams();
    const [dataset, setDataset] = useState(null);

    useEffect(() => {
        if (typeof seriesUid === 'string' || seriesUid instanceof String) {
            console.log(seriesUid)
            fetch("http://localhost:8000/series/" + seriesUid)
            .then((response) => response.json())
            .then((data) => {
                setDataset(data.seriesMetadata);
                console.log(data.seriesMetadata);
            })
            .catch((error) => console.error("Error fetching data:", error));
        }
      }, []);
    
    if (dataset == null) {
        return (
            <img src="/loading.gif" alt="Loading"/>
        )
    }
    else {
        return (
            <></>
        );
    }
}

export default SeriesMetadata;