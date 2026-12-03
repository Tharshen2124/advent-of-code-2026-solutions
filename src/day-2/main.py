program = "googgrgorgvogbbgvgrgbogrvrbgogrgbvgovorbggogrvgvorogroogrorggovvbrggobogogoorovorgoovoooorvgvgbbovggbgrrggorgvorrbrvogrbgbrrobvvggbogoggrbgooggbvrborgvogbbobboogooororrggoobbrooogovggbgovgooobooggobrvobgoovvgbogboovvggogoggboobggobrobgrroobovrbvborbogovvroogbggvbbbggovobgbbrrvrbvvoovbgbgbggobvbbgggbrgogoroooooovrrgbrobggvroggbggorogbrgrogooroggbvorgggbvvorggoboooboogrvggggbovogvvbggrgovgggggvrrgoovgrrrbvvrggovgggoggbobborgvvgogrgoogogroovgggrgggoorgvogrgovgoggrggrgvooggoovobbgbbvvovgvbgbrovorogvobbborgogggrborbbvgbbvvgoovggvgbrgobbrbogbobbrvgrgvrovvvbbvvgvgboooggvrrvggogbogbgrooogoobvrbovgggbgvbvvgoovrggorgggvooggoovbgoobrbovrgobgbbrvgovrgbogobgobrrvvgvrvrboroobbrvvgrovobbgoogbrrggbggbgrbrbobggvovbgggovvgvoooggvobvgbvgrgbgbgboogobogggrobgovgovgvorogggrrbroggogrgrobrggovoggorrrbrgrgggbovvgvbroggrvgogoboogoogbvbobobbgborgggvbgoogbvgbgobvroovogobovgbvrbbbbrbgogggbbvvrgbrooovbvbbrggrobvgorogvgrgobogbrvggrrbrvbggbvoggvgrrrobb"

colourStepMap = {
    'r' : 0,
    'o' : 1,
    'y' : 2,
    'g' : 3,
    'b' : 4,
    'v' : 5,
}

# had to AI for part 2 cause i got stuck
def part2(program):
    total = 6 * len(program)
    for i, c in enumerate("oygbv", start=1):
        if c in program:
            return total - (6 - i)
    return total  # program is all red


def calculateCount(colourStepMap, program) -> int :
    count = 0
    for index, colour in enumerate(program):
        if count == 0 and colour != 'r':
            count += colourStepMap[colour]
        elif count == 0 and colour == 'r': 
            count += colourStepMap[colour] + 6
        elif (colourStepMap[colour] - colourStepMap[program[index - 1]]) <= 0:
            count += (colourStepMap[colour] - colourStepMap[program[index - 1]]) + 6 
        else:
            count += colourStepMap[colour] - colourStepMap[program[index - 1]]

    return count


count = calculateCount(colourStepMap, program)
value = part2(program)

print(count)
print(value)