import React from 'react';
import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import { Link } from "react-router-dom";
import Table from 'react-bootstrap/Table';

function Series() {
    const [dataset, setDataset] = useState(null);

    useEffect(() => {
        fetch("http://localhost:8042/instances")
            .then((response) => response.json())
            .then((data) => {
                setDataset(data);
                console.log(data);
            })
            .catch((error) => console.error("Error fetching data:", error));
      }, []);
    
    if (dataset == null) {
        return (
            <img id="loading" src="/loading.gif" alt="Loading"/>
        )
    }
    else {
        return (
            <></>
        );
    }
}

export default Series;