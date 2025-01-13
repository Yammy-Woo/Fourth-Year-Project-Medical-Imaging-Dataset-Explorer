import { Link } from "react-router-dom";

import Button from 'react-bootstrap/Button';
import Form from 'react-bootstrap/Form';

function Sidebar({ type, attributes }) {
    const filters = () => {
        if (type === "collections") {
            console.log(attributes);
            for (attribute)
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