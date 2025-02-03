import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import Table from 'react-bootstrap/Table';

function Patients() {
    const { collection } = useParams();
    const [dataset, setDataset] = useState(null);

    useEffect(() => {
        if (typeof collection === 'string' || collection instanceof String) {
            console.log(collection)
            fetch("http://localhost:8000/" + collection + "/patients/")
            .then((response) => response.json())
            .then((data) => {
                setDataset(data.patients);
                console.log(data.patients)
            })
            .catch((error) => {
                console.error("Error fetching data:", error);
                setDataset([]);
            });
        }
      }, []);
    
    if (dataset == null) {
        return (
            <img id="loading" src="/loading.gif" alt="Loading"/>
        )
    }
    else if (dataset == []) {
        return (
            <p>There is no item in this collection.</p>
        )
    }
    else {
        return (
            <Table striped bordered hover>
            <thead>
                <tr>
                
                </tr>
            </thead>
            <tbody>
                {Array.isArray(dataset) && dataset.map((item, index) => (
                    <tr key={index}>
                        
                    </tr>
                ))}
            </tbody>
            </Table>
        );
    }
}

export default Patients;