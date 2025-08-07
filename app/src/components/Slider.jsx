export default function Slider({ title, min, max, onChange, stateValue }) {

    const onChangeHandler = (callback, value) => {
        if (callback)
            callback(value);
    };

    return (
        <div className="ml-4 mr-4 mt-3">
            <div>
                <label className="ml-1">{title} {stateValue}</label>
            </div>
            <input type="range" value={stateValue} min={min} max={max} className="w-full" onChange={(e) => onChangeHandler(onChange, e.target.value)}></input>
        </div>
    );
}