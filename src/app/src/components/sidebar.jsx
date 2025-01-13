import { Link } from "react-router-dom";

import Button from 'react-bootstrap/Button';
import Form from 'react-bootstrap/Form';

function Sidebar({ type, attributes }) {
    const choices = {};
    const filters = () => {
        if (type === "collections") {
            console.log(attributes);
            ["data_types", "cancer_locations", "cancer_types"].map((attribute) => {
                choices[attribute] = new Set();
                for (var item in attributes) {
                    if (Array.isArray(item)) {
                        for (var i of item) {
                            choices[attribute].add(i);
                        }
                    }
                    else if (typeof attribute === 'string' || attribute instanceof String) {

                    }
                }
            })
            return
        }
    }
    return (
        <div id="sidebar">
            <Form className="d-flex">
                  <Form.Control
                    type="search"
                    placeholder="Search"
                    className="me-2"
                    aria-label="Search"
                  />
                  <Button variant="outline-success">Search</Button>
            </Form>
            <h3>Filters</h3>
        </div>
    );  
}

export default Sidebar;