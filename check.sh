for i in {30..39}
do
	for j in {40..49}
	do
		printf "\033[1;%s;%sm Current: i = $i j = $j\033[0m " $i $j
	done
echo -e "\n"
done
