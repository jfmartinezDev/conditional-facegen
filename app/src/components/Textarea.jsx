export default function Textarea({ title, placeholder, height, onChange, stateValue }) {

    const onChangeHandler = (callback, value) => {
        if (callback)
            callback(value);
    };

    return (
        <div className='ml-4 mr-4 mt-3'>
            {title}
            <textarea
                id="prompt"
                name="prompt"
                placeholder={placeholder}
                value={stateValue}
                onChange={(e) => onChangeHandler(onChange, e.target.value)}
                rows={1}
                style={{ minHeight: `${height}px` }}
                className={`w-full pt-2 pb-2 pl-4 pr-4 overflow-hidden border border-gray-300 rounded-xl focus:outline-none focus:ring-0 text-lg bg-transparent`}
                onInput={(e) => {
                    e.target.style.height = "auto";
                    e.target.style.height = `${e.target.scrollHeight}px`;
                }}
            />
        </div>
    );
}