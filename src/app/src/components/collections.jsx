import { useState, useEffect } from "react";
import { Link } from "react-router-dom";
import Table from 'react-bootstrap/Table';
import Sidebar from './sidebar';

function Collections() {
    const [dataset, setDataset] = useState(null);

    useEffect(() => {
        fetch("http://localhost:8000/collections/")
          .then((response) => response.json())
          .then((data) => {
            console.log(data)
            setDataset(data.collections);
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
            <div id="collections">
                <Sidebar type={"collections"} attributes={dataset}/>
                <div className="content">
                    <Table className="react-table" striped bordered hover>
                    <thead>
                        <tr>
                        <th>Collection ID</th>
                        <th>Title</th>
                        <th>Subjects</th>
                        <th>Accessibility</th>
                        <th>Data Types</th>
                        <th>Cancer Locations</th>
                        <th>Cancer Types</th>
                        <th>Modified</th>
                        </tr>
                    </thead>
                    <tbody>
                        {Array.isArray(dataset) && dataset.map((item, index) => (
                            <tr key={index}>
                                {/* <td><Link to={`/${item.Collection}/series`} state={{ collection: item }} className="link">{item.collection}</Link></td> */}
                                <td>{item.id}</td>
                                <td><Link to={`/${item.slug}/series`} state={{ collection: item }} className="link">{item.title.rendered}</Link></td>
                                <td>{item.subjects}</td>
                                <td>{item.collection_page_accessibility}</td>
                                <td>{item.data_types.join(", ")}</td>
                                <td>{item.cancer_locations.join(", ")}</td>
                                <td>{item.cancer_types.join(", ")}</td>
                                <td>{item.modified}</td>
                            </tr>
                        ))}
                    </tbody>
                    </Table>
                </div>
            </div>
        );
    }
}

export default Collections;