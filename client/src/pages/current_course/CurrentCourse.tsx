import { useEffect, useState } from "react";
import { useLocation } from "react-router-dom";
import api from "../../api/axios";
import type { Lesson, Topic, TopicResponse } from "../../api/topic";
import AcComp from "../../components/ui/AcComp";
import type { Exercise, ExerciseResponse } from "../../api/exercise";
import Test from "../../components/ui/Test";


const CurrentCourse = () => {

    const location = useLocation();
    const { course_id } = location.state || {};

    const [topics, setTopics] = useState<Topic[]>([]);
    const [selectedLesson, setSelectedLesson] = useState<Lesson | null>(null);
    const [exercise, setExercise] = useState<Exercise | null>(null)


    useEffect(() => {

        if (!course_id) return;


        const getTopics = async () => {

            try {

                const access_token = localStorage.getItem("token");

                const result = await api.get<TopicResponse>(
                    `/user/courses/${course_id}`,
                    {
                        headers: {
                            Authorization: `bearer ${access_token}`
                        }
                    }
                );

                setTopics(result.data.data);

            } catch (error) {

                console.error(error);

            }

        };

        getTopics();
        

    }, [course_id]);

    useEffect(() => {
        const getExercise = async () => {
            try {

                const access_token = localStorage.getItem("token");

                const result = await api.get<ExerciseResponse>(
                    `/user/courses/lesson/${selectedLesson?.lesson_id}`,
                    {
                        headers: {
                            Authorization: `bearer ${access_token}`
                        }
                    }
                );

                setExercise(result.data.data)

            } catch (error) {

                console.error(error);

            }
        }
        
        getExercise();
    }, [selectedLesson])


    return (

        <div className="
            min-h-screen w-full overflow-x-hidden
            p-4
        ">

            <div className="
                w-full
                h-full
                flex
                flex-row
                gap-6
            ">


                {/* LEFT */}

                <div className="
                    w-[320px]
                    shrink-0

                    rounded-3xl
                    border
                    border-white/40

                    bg-white/20
                    backdrop-blur-2xl

                    shadow-xl

                    p-4
                ">

                    <h2 className="
                        text-xl
                        font-semibold
                        mb-4
                    ">
                        Содержание курса
                    </h2>


                    <div className="space-y-2">

                        {topics.map((topic) => (

                            <AcComp
                                key={topic.topic_id}
                                topic={topic}
                                selectedLesson={selectedLesson}
                                onLessonClick={setSelectedLesson}
                            />

                        ))}

                    </div>

                </div>

                

                {/* RIGHT */}

                <div className="flex flex-col flex-1 min-w-0">
                    <div className="
                    flex-1

                    min-w-0

                    rounded-3xl
                    border
                    border-white/40

                    bg-white/20
                    backdrop-blur-2xl

                    shadow-xl

                    p-8
                ">

                    {selectedLesson ? (

                        <div className="max-w-4xl">

                            <h1 className="
                                text-3xl
                                font-bold
                                mb-3
                            ">
                                {selectedLesson.name}
                            </h1>


                            <p className="
                                text-gray-600
                                mb-8
                            ">
                                {selectedLesson.desc}
                            </p>


                            <div className="
                                whitespace-pre-wrap
                                leading-7
                            ">
                                {`${selectedLesson.content}`}
                            </div>

                        </div>

                    ) : (

                        <div className="
                            h-full
                            flex
                            items-center
                            justify-center
                            text-gray-500
                        ">

                            Выберите урок слева

                        </div>

                    )}

                </div>
                
                {/* EXERCISES PART */}
                <div className="flex flex-col">

                <h1 className="text-2xl font-bold text-black m-4">You should test your-self</h1>
                {exercise ? <Test questions={exercise?.questions}></Test> : <div></div>}
                
                
                </div>


                </div>


            </div>

        </div>

    );
};


export default CurrentCourse;