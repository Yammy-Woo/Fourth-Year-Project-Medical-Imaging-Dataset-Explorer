import { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import Table from 'react-bootstrap/Table';

function Collections() {
    const [dataset, setDataset] = useState(null);

    useEffect(() => {
        fetch("http://localhost:8000/collections/")
          .then((response) => response.json())
          .then((data) => {
            setDataset(data.collections);
          })
          .catch((error) => console.error("Error fetching data:", error));
      }, []);
    
    if (dataset == null) {
        return (
            <img src="/loading.gif" alt="Loading"/>
        )
    }
    else {
        return (
            <>
                <Table striped bordered hover>
                <thead>
                    <tr>
                    <th>Collection ID</th>
                    <th>Title</th>
                    <th>Subjects</th>
                    <th>Data Types</th>
                    <th>Cancer Locations</th>
                    <th>Cancer Types</th>
                    <th>Modified</th>
                    </tr>
                </thead>
                <tbody>
                    {Array.isArray(dataset) && dataset.map((item, index) => (
                        <tr key={index}>
                            <td>{item.id}</td>
                            <td>{item.title.rendered}</td>
                            <td>{item.subjects}</td>
                            <td>{item.data_types.join(", ")}</td>
                            <td>{item.cancer_locations.join(", ")}</td>
                            <td>{item.cancer_types.join(", ")}</td>
                            <td>{item.modified}</td>
                            <td>
                                <Link to={`/${item.slug}/series`}>View Dataset</Link>
                            </td>
                        </tr>
                    ))}
                </tbody>
                </Table>
            </>
        );
    }
}

export default Collections;