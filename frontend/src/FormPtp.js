import React, { useState, useEffect } from 'react';

const FormPtp = () => {
  const [formData, setFormData] = useState({
    title: '',
    description: '',
    pageCode: 'ptp',
    // randomSpeaker: false,
    randomSpeaker: true,
    selectedSpeaker: '',
    speakers: [],
  });


  // 2023/11/29 added
  // Fetch speakers when the component mounts
  useEffect(() => {
    const fetchSpeakers = async () => {
      try {
        const response = await fetch('http://localhost:8765/speakers_en'); // Update the port as per your FastAPI server
        if (response.ok) {
          const data = await response.json();
          console.log('----- FormPtp 100')
          console.log(data)
            setFormData((prevData) => ({
            ...prevData,
            speakers: data.speakers,
          }));
        } else {
          console.error('Failed to fetch speakers from the backend.');
        }
      } catch (error) {
        console.error('Error during fetch:', error);
      }
    };

    fetchSpeakers();
  }, []); // Empty dependency array ensures this effect runs only once




  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    const newValue = type === 'checkbox' ? checked : value;

    setFormData((prevData) => ({
      ...prevData,
      [name]: newValue,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      // Send only the selected speaker to the backend
      const selectedSpeakerData = {
        title: formData.title,
        description: formData.description,
        pageCode: formData.pageCode,
        randomSpeaker: formData.randomSpeaker,
        selectedSpeaker: formData.selectedSpeaker,
      };

      const response = await fetch('http://localhost:8765/submit', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(selectedSpeakerData),
      });

      if (response.ok) {
        console.log('Form data sent to the backend successfully!');
      } else {
        console.error('Failed to send form data to the backend.');
      }
    } catch (error) {
      console.error('Error during fetch:', error);
    }
  };

  return (
    <form onSubmit={handleSubmit} className="form-container">
      <div className="form-field">
        <label>
          Title:
          <input
            type="text"
            name="title"
            value={formData.title}
            onChange={handleChange}
          />
        </label>
      </div>

      <div className="form-field">
        <label>
          Description:
          <textarea
            name="description"
            value={formData.description}
            onChange={handleChange}
            rows={10}
            cols={75}
          />
        </label>
      </div>

      <div className="form-field">
        <label>
          Random Speaker:
          <input
            type="checkbox"
            name="randomSpeaker"
            checked={formData.randomSpeaker}
            onChange={handleChange}
          />
        </label>
      </div>

      <div className="form-field">
        <label>
          Speaker(English):
          <select
            name="selectedSpeaker"
            value={formData.selectedSpeaker}
            onChange={handleChange}
            disabled={formData.randomSpeaker}
          >
            <option value="" disabled>
              Select a speaker
            </option>
            {formData.speakers.map((speaker) => (
              <option key={speaker[0]} value={speaker[0]}>
                {speaker[0]}
              </option>
            ))}
          </select>
        </label>
      </div>

      <div className="form-field">
        <button type="submit">Submit</button>
      </div>
    </form>
  );
};

export { FormPtp };
