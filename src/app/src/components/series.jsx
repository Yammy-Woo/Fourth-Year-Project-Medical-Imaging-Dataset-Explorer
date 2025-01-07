import { useState, useEffect } from "react";
import { useParams } from "react-router-dom";
import { Link } from "react-router-dom";
import Table from 'react-bootstrap/Table';

function Series() {
    const { collection } = useParams();
    const [dataset, setDataset] = useState(null);

    useEffect(() => {
        if (typeof collection === 'string' || collection instanceof String) {
            console.log(collection)
            fetch("http://localhost:8000/" + collection + "/series/")
            .then((response) => response.json())
            .then((data) => {
                setDataset(data.series);
                console.log(data.series);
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
            <Table striped bordered hover>
            <thead>
                <tr>
                    <th>Series Number</th>
                    <th>Patient ID</th>
                    <th>Body Part</th>
                    <th>Modality</th>
                    <th>Image Count</th>
                    <th>Date</th>
                </tr>
            </thead>
            <tbody>
                {Array.isArray(dataset) && dataset.map((item, index) => (
                    <tr key={index}>
                        <td>{item.SeriesNumber}</td>
                        <td>{item.PatientID}</td>
                        <td>{item.BodyPartExamined}</td>
                        <td>{item.Modality}</td>
                        <td>{item.ImageCount}</td>
                        <td>{item.SeriesDate}</td>
                        <td>
                            <Link to={`/series/${item.SeriesInstanceUID}`}>View Series</Link>
                        </td>
                    </tr>
                ))}
            </tbody>
            </Table>
        );
    }
}

export default Series;