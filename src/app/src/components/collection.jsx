import { useState, useEffect } from "react";
import { useParams, useLocation } from "react-router-dom";
import DOMPurify from 'dompurify';
import { Link } from "react-router-dom";
import Table from 'react-bootstrap/Table';
import Sidebar from './sidebar';

function Collection() {
    const location = useLocation();
    const { collection } = location.state || {};
    const [dataset, setDataset] = useState(null);

    useEffect(() => {
        if (typeof collection.slug === 'string' || collection.slug instanceof String) {
            console.log(collection)
            console.log("http://localhost:8000/" + collection.slug + "/series/");
            fetch("http://localhost:8000/" + collection.slug + "/series/")
            .then((response) => response.json())
            .then((data) => {
                setDataset(data.series);
                console.log(data.series);
                if (data.series == null) {
                    setDataset([]);
                }
            })
            .catch((error) => {
                console.error("Error fetching data:", error);
                setDataset([]);
            });
        }
      }, []);
    
    if (!Array.isArray(dataset)) {
        return (
            <img id="loading" src="/loading.gif" alt="Loading"/>
        )
    }
    else {
        return (
            <div id="collection">
                <Sidebar type={"series"} attributes={dataset}/>
                <div className="content">
                    <h1>{collection.slug}</h1>
                    <div id="collection-summary" dangerouslySetInnerHTML={{ __html: DOMPurify.sanitize(collection.collection_summary) }} />
                    <h3>Number of items: {dataset.length}</h3>
                    <Table className="react-table" striped bordered hover>
                    <thead>
                        <tr>
                            <th>Series Description</th>
                            <th>Patient ID</th>
                            <th>Body Part</th>
                            <th>Modality</th>
                            <th>Image Count</th>
                            <th>Series Date</th>
                        </tr>
                    </thead>
                    <tbody>
                        {Array.isArray(dataset) && dataset.map((item, index) => (
                            <tr key={index}>
                                <td><Link to={`/series/${item.SeriesInstanceUID}`} className="link">{item.SeriesDescription}</Link></td>
                                <td>{item.PatientID}</td>
                                <td>{item.BodyPartExamined}</td>
                                <td>{item.Modality}</td>
                                <td>{item.ImageCount}</td>
                                <td>{item.SeriesDate}</td>
                            </tr>
                        ))}
                    </tbody>
                    </Table>
                </div>
            </div>
        );
    }
}

export default Collection;